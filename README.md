# DOCX to PDF

A small Python command-line tool that converts a DOCX file to PDF using LibreOffice.

## Requirements
- Python 3
- LibreOffice, with soffice on PATH or installed in the default Windows location

## Usage
`python docx_to_pdf.py "path/to/document.docx"`

Run without an argument to enter a path at the prompt.
The PDF is saved beside the input. Existing PDFs are not overwritten.

## Checks
Tested on Windows with Python 3.14 and LibreOffice using a sample DOCX.
Missing and non-DOCX inputs and an existing output were also checked.
