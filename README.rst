Description
===========

This repository is for development of proposed changes to the Unified Extensible Firmware Interface (UEFI) Specification, maintained by the UEFI Forum, Inc.

DO NOT USE THIS REPOSITORY FOR REFERENCE PURPOSES. See https://uefi.org/specifications for the current published version of this specification.

Source files for this specification are maintained in the reStructuredText (rST) format, using enhancements supported by
the Sphinx documentation generator. For more information about rST and Sphinx, see https://www.sphinx-doc.org/en/master/index.html.

Issues relating to this specification are currently tracked at https://mantis.uefi.org/. Contact admin@uefi.org if you need assistance using Mantis.


Downloading and Editing Content
===============================

1. If you don't already have a GitHub user account, create one at https://github.com/join.

2. Request access to this repository by sending an email with your GitHub user ID to kevin.w.shaw@intel.com or admin@uefi.org. You will receive notification via GitHub when your access is approved.

3. If you don't already have a git client, install one from https://git-scm.com/download/. Also see available git GUI tools at https://git-scm.com/downloads/guis/.

4. If you are working from behind a firewall, configure git to use a proxy for access as described at https://gist.github.com/evantoli/f8c23a37eb3558ab8765. If these instructions don't resolve git access errors, ask your IT department or coworkers for required proxy settings.

5. Clone the spec repository to an empty folder on your computer, using either the green "Code" button in the online git interface, or the following git CLI command:
   - gh repo clone UEFI/ACPI_spec

6. Edit spec content source files using any text editor:
   - You will find the files to be edited in the “source” folder and subfolders, in files ending with the ".rst" extension.
   - For more information about editing reStructuredText, see the Style Guide notes below and detailed rST info at https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html.

At this point you could submit changes to the GitHub repository without any further tools, but see the next section for how to run a local build first to check your work.


Running local builds
====================

For Intel Employees: In any of the installation steps below, if you are receiving errors such as "Could not retrieve install package information" or "Timeout Reached" and you are working remotely: try turning your Intel VPN on/off (the opposite of whatever it was previously). Different computers are configured in different ways, which is why toggling the VPN connection is recommended if encountering installation troubles.

7. Get Python 3 from https://www.python.org/downloads/.

   - If you are installing on Windows, be sure to check the box for “Add Python to environment variables”, or you’ll have to manually edit your Windows   Environment Variables (PATH settings) to include your Python application directory.

      - If you do not want to manually go in and change the PATH variable, you can run the Python installer again (the .exe file) and click on "Modify" then the "Next" button and that will get you to the Advanced Option page. Check the box that says "Add Python to environment variables" next to it and click "Install" to add Python to the PATH env variable

8. Install the Sphinx documentation generator and related tools per instructions at https://www.sphinx-doc.org/en/master/usage/installation.html .

   - Also install the "ReadTheDocs Sphinx Theme" by running the command-line instruction "pip install sphinx_rtd_theme==0.3.0" (see https://sphinx-rtd-theme.readthedocs.io/en/stable/).

      - For now, a deprecated version of sphinx_rtd_theme (0.3.0) must be installed due to a conflict with the CSS in the source files and the handling of the CSS in the newest ReadTheDocs theme package

9. Install Perl using https://www.activestate.com/products/perl/downloads/.

10. Install MikTek from https://miktex.org/download.

   - After installing, run the MikTek Console to check for updates and install the latexmk package. See https://miktex.org/howto/miktex-console and https://github.com/thomasjo/atom-latex/wiki/Using-latexmk-with-MiKTeX for more information.
   - Windows users will need to make sure that the directory path containing latexmk.exe is added to the Windows Environment Variables path definition.

11. OPTIONAL - Download and install the iASL compiler if you want to check ASL code samples before committing changes. Not recommended unless you are specifically trouble-shooting ASL:

   - On Ubuntu Linux, run "sudo apt install acpica-tools"
   - On fedora or redhat Linux, run "sudo dnf install acpica-tools".
   - On Windows, download the compressed (zip) file from https://acpica.org/downloads/binary-tools and unzip that content to your Program Files folder, then add the new folder to your Windows Environment Variables PATH definition.

12. To run local formatted builds of the documentation, do the following:

   - Open a command-line interface window (e.g. DOS or PowerShell).
   - Change your working directory to the folder you created when cloning this repository.
   - Type “make html” and run that command.
   - After a brief pause, you should see Sphinx run and generate a browser-viewable version of the spec in your local subfolder build/html. Open the index.html file to view this content.
   - If you can successfully run the HTML build, try also running “make latexpdf” to generate a PDF version of the spec. Note that running this build may trigger the installation of several required packages, and generate a long list of non-fatal formatting errors. If the PDF build succeeds, the PDF output will be in your local repository subfolder build/latex.

Submitting Changes
==================

13. Submit proposed changes to this specification as pull requests to the master repository, and put a link to the pull request in a relevant Mantis item (https://mantis.uefi.org/). Remember to fetch other changes from the master repo to your local copy before submitting your pull request.


Editing Content
===============

To edit the content in the .rst files, see https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html.

RST content is similar to markdown, with some key difference:
  - Headers are defined by a separate line of underline characters, rather than # signs before the header text.
  - There are more options for defining tables, as described at https://www.sphinx-doc.org/en/master/usage/restructuredtext/directives.html#table-directives.
  - Internal cross-reference links use a :ref:`link-label` format, while external links can just be the web address.
  - There are several ways to define code blocks, per https://www.sphinx-doc.org/en/1.7/markup/code.html.

Also note the Style Guide standards for this specification described below.

In either OS, the formatting output will be generated in the "build" directory of your local repository.

Submitting Changes
==================

To submit proposed changes to the GitHub copy of this repository, fetch any recent changes from there first and then submit your changes as a pull request.
After submitting your request, put a link for that in the notes for a relevant Mantis item (see https://mantis.uefi.org/).


Style Guide (READ THIS)
=======================

This specification uses the following standards for defining various items in the reStructuredText (rST) source files.

Section Headings
----------------

Section headings in reStructuredText consist of an optional cross-reference label (.. _label-name:) followed by a blank line,
then a text title followed by a line of repeated characters to indicate the heading level. For purposes of this specification,
include the heading labels for at least levels 1-4.

Example:

   .. _battery-management:

   Battery Management
   ------------------
<<<<<<< HEAD

   Some text and other content here.
=======
 
   Some text and other content here.  
>>>>>>> main

Note: The above example can be cross-referenced from elsewhere in the spec using :ref:`battery-management` or :numref:`battery-management`.


The heading level characters used in this specification are as follows::

  | Heading Level | Underline Character    |
  |---------------|------------------------|
  | H1            | ======                 |
  | H2            | ------                 |
  | H3            | ###### (upper-case 3)  |
  | H4            | $$$$$$ (upper-case 4)  |
  | H5            | %%%%%% (upper-case 5)  |
  | H6            | ^^^^^^ (upper-case 6)  |

Note that the number of underline characters must be at least as many as the number of characters in the section title. Extra underline characters are acceptable.

For headings H7 and lower, just use bold formatting (**My Heading Title**) followed by a blank line before the section content.

Tables (list tables)
--------------------

RST supports multiple source file table formats. This specification mostly uses "list tables" for large tables, plus a few small "grid tables" where it is convenient to do so.

*List tables* start with a list-table directive followed by the displayed table name, then the cross-reference name, an optional header row declaration, optional column width values, and a "longtable" class definition to prevent tables from running off the bottom of a page in PDF outputs. Everything in a list table after the directive line must be indented at least three spaces; a blank line followed by left-aligned content ends the list table definition.

In a list table, use an asterisk indented by three spaces to indicate the start of each row. Each cell in a row is then indicated by a dash indented two more spaces (total of five spaces), followed by a space and then the cell text. Each row in a table must have the same number of cells (columns) or the build output will give an error and drop the table from the output.

EXAMPLE::

.. list-table:: **My List Table Name**   {Displayed name of table in output file. Asterisks to get bold text.}
   :name: my-list-table-name             {RST cross-reference name}
   :header-rows: 1                       {use for all tables with column headings}
   :widths: 33 33 33                     {optional column width values; typically add to 100 except for small tables}
   :class: longtable                     {prevents large tables from running off bottom of page in output}

   *                                     {new row marker}
     - First column text                 {each line in source file is one cell in table}
     - Second column text. A single line of the source file can contain large amounts of text, so don’t put line breaks in paragraphs.
     - Third column text.                {note: no blank line after the last cell in a row.}
   *                                     {new row marker}
     - First column text                 {each line in source file is one cell in table}
     - Second column text. A single line of the source file can contain large amounts of text, so don’t put line breaks in paragraphs.
     - Third column text.                {note: one blank line after the last cell in a table.}

Any text following a table needs to be preceded by a blank line and left-aligned to indicate a return to normal text.

Note: if specific text formatting such as bulleted items is required with a list table cell, some trial and error will be needed to figure out the best way to do that in RST.

*Grid tables* use specific characters to indicate the boundaries of cells and tables, as shown in the example below.
This table format is mainly suitable for small tables with limited text content that does not get edited frequently,
as keeping the cell boundaries lined up can be tedious and time-consuming. Grid tables are created by default when using Pandoc to create RST content from other formats::

  +-----------------------+-----------------------+-----------------------+
  | Byte #1               | (Command byte Header) | Interrupt on IBF=0    |
  +-----------------------+-----------------------+-----------------------+
  | Byte #2               | (Address byte to      | No Interrupt          |
  |                       | read)                 |                       |
  +-----------------------+-----------------------+-----------------------+
  | Byte #3               | (Data read to host)   | Interrupt on OBF=1    |
  +-----------------------+-----------------------+-----------------------+


Images / Figures
----------------

For simple images that do not need to be labeled or indexed, you can use an image directive of the form [.. image:: image-name.png].
But it is usually better to use the more flexible figure directive, as shown in the example below. This example incorporates
an image file "interrupt_model.png," with a cross-reference name "interrupt-model," and a figure caption "Interrupt Model" ::

  .. figure:: Images/interrupt_model.png
     :name: interrupt-model
     :align: center

     Interrupt Model
     {blank line to end figure definition}


Code blocks
-----------

A generic (non-ASL) code sample can be started using the code-block directive, as shown in the following example. In this example,
an optional language definition for "C" programming is specified::

  .. code-block:: c

     typedef struct acpi_table_header
     {
        char Signature[4];
        UINT32 Length;
        UINT8 Revision;
        UINT8 Checksum;
        char OemId[6];
        char OemTableId[8];
        UINT32 OemRevision;
        char AslCompilerId[4];
        UINT32 AslCompilerRevision;
      } ACPI_TABLE_HEADER;
   {blank line to end code block}

**ACPI Source Language (ASL) code blocks**

The ACPI specification defines a special programming language called ACPI Source Language (ASL).
In the RST source files for this specification, we use a custom Sphinx directive "code-block-asl"
to support ASL code examples, such as the one shown below::

  .. code-block-asl::

     {blank line}
     DefinitionBlock ("", "DSDT", 2, "", "", 0x0)
     {
        Method (DS01)
        {
        }
     }
  {blank line to end ASL code sample}

For ASL code fragments that do not include a DefinitionBlock declaration,
use the custom "code-block-asl-snippet" directive as shown below::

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
  {blank line to end snippet definition}

In this example, the "hideline:" keyword indicates lines that will be included during compilation,
but will not be displayed in the actual documentation. By using the hideline keyword,
ASL can be documented correctly and allows for simple and readable examples.

For more information, see the file in this repository at source/_ext/aslcode.py


<<<<<<< HEAD
ACPI Source Language (ASL) and ACPI Machine Language (AML) Grammar
=======
ACPI Source Language (ASL) and ACPI Maching Language (AML) Grammar
>>>>>>> main
------------------------------------------------------------------

Since the ACPI specification defines a language, there are several instances where language grammars are defined.
Any text that defines language grammar can be written using the "productionlist" directive, as shown in the following example::

  .. productionlist::

     SuperName : NameString | ArgTerm | LocalTerm | DebugTerm |
               : Type6Opcode | MethodInvocationTerm
     Target    : Nothing | SuperName
     TermArg   : Type2Opcode | DataObject | ArgTerm | LocalTerm |
               : NameString | SymbolicExpression
     MethodInvocationTerm : NameString( // NameString => Method
               : ArgList
               :  ) => Nothing | DataRefObject
