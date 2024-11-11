'''
    Custom ACPI Source Language (ASL) directive for ReStructuredText/Sphinx
 

    This extension implementes a custom directive that is meant to indicate a
    block of ASL code and a block of ASL snippet.

    Here is a simple example of the aslcode directive:

    .. code-block-asl::

       DefinitionBlock ("", "DSDT", 2, "Intel", "_DSDT_01", 0x00000001)
       {
           Method (DS01)
           {
           }
       // missing closing brace...

    Notice that the above example does not contain a closing brace for the ASL
    DefinitionBlock keyword. Therefore, this ASL code is incorrect. By using the
    aslcode directive, the ASL code is compiled by iASL during sphinx build.
    If the code does not compile, a build warning will be emitted along with any
    iASL compiler error messages. Using this directive facailtates writing RST
    with correct ASL code.

    Another directive implemented by this extension is the aslsnippet extension.

    .. code-block-asl-snippet::

            hideline: Device (XYZ) {}
            hideline: Name (CREG, 0x0)
            hideline: Name (DREG, 0x0)
            Scope (\XYZ)
            {
                Name (BAR, 5) // Creates \XYZ.BAR
                Method (FOO, 1)
                {
                    Store (BAR, CREG) // same effect as Store (\XYZ.BAR, CREG)
                    Name (BAR, 7) // Creates \XYZ.FOO.BAR
                    Store (BAR, DREG) // same effect as Store (\XYZ.FOO.BAR, DREG
                    Name (\XYZ.FOOB, 3) // Creates \XYZ.FOOB
                }
            }

    This extension should be used for code samples that do not need the ASL
    DefinitionBlock declaration. In this example, the "hideline:" keyword
    indicates lines that will be included during compilation but will not be
    displayed in the actual documentation. By using the hideline keyword, ASL
    can be documented correctly and allows for simpler and more readable
    examples.

    Much of the code conatined in this is derived from the sphinx extension
    tutorials and the docutils reference.

    http://www.sphinx-doc.org/en/master/development/tutorials/index.html
    http://docutils.sourceforge.net/docs/ref/doctree.html

    Another approach to implementing ASL support in Sphinx involves adding
    support for ASl in the code and code-block directives as wells as rstcheck.
    These directives allow the writer to indicate code as well as the name of
    the language. This allows the pygments sytax highlighter to properly
    highlight the language. However, this approach involves implementing an ASL
    lexer in python and any updates to the ASL language will need to be
    maintained in this lexer. There is an existing ASL parser as a part of
    ACPICA. This lexer/parser is implemented in the C programming language. One
    idea is to have the python lexer call into the ACPICA lexer/parser to parse
    the ASL. By adding support in rstcheck, code and code-blocks can be used
    rather than a custom extension. However, this approach requires more
    resources.
'''

import os
import tempfile
import subprocess

from docutils import nodes
from docutils.parsers.rst import Directive
from sphinx.errors import ExtensionError
from sphinx.util import logging

# These errors do not warrant breaking of the entire build so iASL errors would
# be emitted as warnings for now. Use this logger to emit warnings.

logger = logging.getLogger ("AslCode")


# Indicates whether to compile each AslCode directive contents

iaslInstalled = True

class AslDirective(Directive):

    has_content = True

    def run (self):
        aslRstContent = ('\n'.join ([k for k in self.content if 'hideline:' not in k]))
        aslCodeContent = self.getCodeContent()

        if iaslInstalled == False:
            return [nodes.literal_block (text = aslRstContent)]

        # iASL compiler is installed.
        # Use it to compile the code block to check for correctness.

        code_file = tempfile.NamedTemporaryFile()

        code_file.write(aslCodeContent.encode())
        code_file.seek(0)
        completed = subprocess.run (["iasl", code_file.name],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE)

        if completed.returncode != 0:
            aslRstContent = "The following codeblock is not compilant with the ACPI specification\n\n"\
                + aslRstContent + "\n\nHere are the errors from iASL:\n\n" + completed.stderr.decode('utf-8')
            logger.warning(aslRstContent)

        return [nodes.literal_block (text = aslRstContent)]

    # AslDirectives may contain content that needs to be hidden from the actual
    # document because it may distract from the context of the content. Content
    # that shoudl be hidden are marked by 'hideline: '. Remove lines that
    # contain this string for the document that is being built.
    def getRstContent(self):
        return '\n'.join ([k for k in self.content if 'hideline:' not in k])

    # This will extract all code content for this node.
    def getCodeContent(self):
        pass

    # Prepare the content for compilation by removing remove hideline and join
    # the content into a single string 
    def _processContent(self):
        return ('\n'.join (map (lambda x: x.replace("hideline: ",""), self.content)))


class AslSnippetDirective(AslDirective):

    # It is assumed that ASL snippets do not have a definition block declaration
    # add a definition block declaration in order to properly compile the snippet.
    def getCodeContent(self):
        aslContent = self._processContent()
        return "DefinitionBlock (\"\", \"DSDT\", 2, \"\", \"\", 0x0)\n{\n" + aslContent + "\n}"


class AslCodeDirective(AslDirective):

    def getCodeContent(self):
        return self._processContent()


def setup(app):

    global iaslInstalled

    # check iasl installation by running "iasl -v"

    try:
        completed = subprocess.run (["iasl", "-v"],
                    stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except:
        iaslInstalled = False
        logger.warning ("iASL compiler is not installed. aslcode compilation will be skippeed.")


    # directive registrations

    app.add_directive ("code-block-asl", AslCodeDirective)
    app.add_directive ("code-block-asl-snippet", AslSnippetDirective)

    return {
        'version': '0.1',
        'parallel_read_safe': True,
        'parallel_write_safe': True,
    }
