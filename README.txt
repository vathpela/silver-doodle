**Overview**

This repository is for development of proposed changes to the Unified Extensible Firmware Interface (UEFI) Specification, maintained by the UEFI Forum, Inc. DO NOT USE THIS REPO FOR PRODUCTION REFERENCE PURPOSES. See https://uefi.org/specifications for the current published version of this information.

Source files for this specification are maintained in ReStructuredText (.rst) format, using enhancements supported by the Sphinx documentation generator. For more information about RST and Sphinx, see https://www.sphinx-doc.org/en/master/index.html. 

Issues and suggestions relating to this specification are currently tracked using Mantis at https://mantis.uefi.org/. Contact admin@uefi.org if you need assistance accessing Mantis. 


**Getting Started**

To access this repository, please contact kevin.w.shaw@intel.com. After you have access, please do the following:

1.	Install a git client (if you don’t have one) from https://git-scm.com/download/. Also see available git GUI tools at https://git-scm.com/downloads/guis/. If you are working behind a firewall, configure git with appropriate port settings to allow communication with this repository (ask your IT department or coworkers for details). 

2.	Clone this repository to an empty folder on your computer. Note that the main content files are the ones in the “source” folder and its subfolders, with file names ending in .rst.  These files can be edited using any text editor. 

3.	Install the Sphinx documentation generator and related tools per instructions at https://www.sphinx-doc.org/en/master/usage/installation.html 
   - If you are on Windows, install Python 3 first from https://www.python.org/downloads/windows/. Be sure to check the box for “Add Python 3.x to PATH”, or you’ll have to manually edit your Windows Environment Variables (PATH settings) to include your Python application directory.  
   
4.	Install or update LaTeX as described at https://www.latex-project.org/get/
   - For Windows, use Miktex from https://miktex.org/download. 
   
5.	Install Perl from https://www.perl.org/get.html

6. Download and install the iASL compiler (for ASL code samples) from https://acpica.org/downloads. 
   - On Ubuntu, you can run "sudo apt install apcica-tools"; on fedora or redhat, run "sudo dnf install acpica-tools".
   - Windows binary files can be found at https://acpica.org/downloads/binary-tools: you may need to manually add the install folder to your Windows environmental variables PATH definition. 

7.	At this point you should be able to run a local formatted build of this specification as follows:
   - Open a command-line interface window (e.g. DOS or PowerShell). 
   - Change your working directory to the folder you created when cloning this repository.
   - Type “make html” and run that command.
   - After a brief pause, you should see Sphinx run and generate a browser-viewable version of the spec in your local subfolder build/html. Open the index.html file to view this content. 
   - If you can successfully run the HTML build, try also running “make latexpdf” to generate a PDF version of the spec. If that build succeeds, the PDF output will be in your local subfolder build/latex. 

8.	After the above steps are completed, you can start editing your local .rst files using the information at https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html. Editing details particular to this specification will be provided below.

9.	Submit proposed changes to this specification as pull requests to the master repository, and put a link to the pull request in a relevant Mantis item (https://mantis.uefi.org/). Remember to fetch other changes from the master repo to your local copy before submitting your pull request. 


**Other Software**

- GNU make (for linux)
- To install all dependencies, run `pip install --user -r requirements.txt`.


**Building the ACPI specification**

*Linux*
To build a local HTML version of the specification, run `make html`  
To build a local PDF version of the specification, run `make latexpdf`  

*Windows*
To build a local HTML version of the specification, run `make.bat html`  
To build a local PDF version of the specification, run `make.bat latexpdf`  

In either OS, the files will be generated in the build subdirectory.


**Style Guide**

This specification uses the following standards for defining various items in the ReStructuredText (RST) source files.  

*Section Headings*

Sections in ReStructuredText (RST) are identified by a text title followed by a line of repeated punctuation characters, starting in column 1 and containing at least as many characters as are present in the section title. For the formal RST definition of such headings, see http://docutils.sourceforge.net/docs/ref/rst/restructuredtext.html#sections. 

The preferred heading level characters for this specification are as follows, where each heading level is represented by the upper-case character for the same number on a typical English keyboard. 

| Heading Level | Underline Character |
|---------------|---------------------|
| H1            | ======              |
| H2            | ------              |
| H3            | ######              |
| H4            | $$$$$$              |
| H5            | %%%%%%              |
| H6            | ^^^^^^              |

For any headings deeper than level 6, just use **bold** formatting for the heading text. 

Headings levels 1-3 should also be preceded by a corresponding RST label to support cross-reference links within the documentation. For more details see http://www.sphinx-doc.org/en/master/usage/restructuredtext/roles.html#cross-referencing-arbitrary-locations. The following is an example of an H2 section heading following the above rules:

```
.. _battery-management
{blank line}
Battery Management
-------------------
{blank line after heading}
{text for this section}
```

This is a secti0n titled "Battery Mangamement" that can be cross-referenced using :ref:`battery-management`. 

*Tables*

RST supports multiple table formats that result in the same output. This specification uses two styles of tables:
grid tables and list tables.

*Grid tables*

Grid tables use specific characters to indicate the boundaries of cells and tables, as shown in the example below. This table format is mainly suitable for small tables with limited text content that does not get edited frequently, as keeping the cell boundaries lined up can be time-consuming. Grid tables are created by default when converting content to RST using Pandoc. 

```
+-----------------------+-----------------------+-----------------------+
| Byte #1               | (Command byte Header) | Interrupt on IBF=0    |
+-----------------------+-----------------------+-----------------------+
| Byte #2               | (Address byte to      | No Interrupt          |
|                       | read)                 |                       |
+-----------------------+-----------------------+-----------------------+
| Byte #3               | (Data read to host)   | Interrupt on OBF=1    |
+-----------------------+-----------------------+-----------------------+
```

*List tables*

List tables organize each cell in a table as a separate line in an RST source file, with indicators to show where each row and cell begin. While not as visually intuitive as grid tables, they are much easier to maintain for tables with many rows or columns, or lengthy text content. 

```
.. list-table:: Frozen Delights!
   :name: frozen-delights
   :widths: 15 10 30
   {blank line}
   * - Treat
     - Quantity
     - Description
   * - Albatross
     - 2.99
     - On a stick!
   * - Crunchy Frog
     - 1.49
     - If we took the bones out, it wouldn't be
       crunchy, now would it?
   * - Gannet Ripple
     - 1.99
     - On a stick!
{blank line to end table definition}
```

*Figures*

To include images or figures in rst, use the "figure" directive, which has more options than "image". The following example includes an image file "interrupt_model.png" with a cross-reference name `interrupt-model` and a figure caption `Interrupt Model`:

``` 
.. figure:: Images/interrupt_model.png
   :name: interrupt-model
   :align: center
   {blank line}
   Interrupt Model
   {blank line to end figure definition}
```

**Code blocks**

A non-ASL code block can be started using the code-block directive, as shown in the following example. In this example the "C" programming language is specified, which is optional for code blocks. 


```
.. code-block:: c
{blank line}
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
```

*ACPI Source Language (ASL) code blocks*

The ACPI specification defines a special programming language called ACPI Source Language (ASL). In the RST source files for this specification, we use a custom Sphinx directive "code-block-asl" to support ASL code examples, such as the one shown below. 

```
.. code-block-asl::
{blank line}
    DefinitionBlock ("", "DSDT", 2, "", "", 0x0)
    {
        Method (DS01)
        {
        }
    }
{blank line to end ASL code sample}
```

For ASL code fragments that do not include a DefinitionBlock declaration, use the custom "code-block-asl-snippet" directive as shown below.

```
{blank line}
.. code-block-asl-snippet::
{blank line}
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
```

In this example, the "hideline:" keyword indicates lines that will be included during compilation but will not be displayed in the actual documentation. By using the hideline keyword, ASL can be documented correctly and allows for simple and readable examples.

For more information, see the file in this repository at source/_ext/aslcode.py

*ACPI Source Language (ASL) and ACPI Maching Language (AML) Grammar*

Since this specification defines a language, there are several instances where language grammars are defined. Any text that defines  language grammar should be written using the `productionlist` directive, as shown in the following example:

```
.. productionlist::
  SuperName : NameString | ArgTerm | LocalTerm | DebugTerm |
            : Type6Opcode | MethodInvocationTerm
  Target : Nothing | SuperName
  TermArg : Type2Opcode | DataObject | ArgTerm | LocalTerm |
          : NameString | SymbolicExpression
  MethodInvocationTerm : NameString( // NameString => Method
                       : ArgList
                       :  ) => Nothing | DataRefObject
```

**Repository Support**

For any other questions regarding use of this repository or the ReStructuredText editing format, contact kevin.w.shaw@intel.com
