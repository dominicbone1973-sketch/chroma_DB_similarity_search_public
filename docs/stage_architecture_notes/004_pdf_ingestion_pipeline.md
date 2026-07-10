# 004 - PDF Ingestion Pipeline

## Stage Purpose

This stage adds the PDF ingestion pipeline for the school course catalog RAG demo.

The goal is to extract readable text from the PDF source file and save it as processed JSON.

The PDF file is treated as the secondary document-style source for the project.

This stage does not create embeddings, ChromaDB collections, similarity search, or RAG responses yet.

## What Will Be Added

This stage adds Python code to extract text from:

`data/source/school_course_catalog_synthetic.pdf`

The PDF ingestion pipeline will:

- open the PDF source file
- extract text from each page
- clean simple whitespace from extracted text
- preserve page numbers
- count extracted characters per page
- create a combined text field
- save the extracted output as JSON

The processed PDF output will be saved to:

`data/processed/course_catalog_pdf_text.json`

This stage adds the file:

`src/chroma_similarity_search/pdf_loader.py`

The shared project configuration is also updated with the PDF processed output path:

`PDF_TEXT_OUTPUT_FILE`

## Why This Matters

Schools often store important academic information in document formats such as PDFs.

A RAG system may need to retrieve information from both structured records and document-style sources.

For this project:

- the XLSX file is the primary structured course catalog source
- the PDF file is the secondary document-style source

PDF ingestion matters because it shows how document content can be extracted before later retrieval stages.

This keeps the demo realistic while still simple enough for a basic/intermediate portfolio project.

## Source Format Variation Note

The XLSX and PDF files represent the same synthetic course catalog, but their processed outputs may contain minor differences.

The XLSX file is structured data. Each course record is loaded from spreadsheet rows and columns, which produces clean JSON records with predictable fields.

The PDF file is a document-style source. Text is extracted from page layouts, so the output may include small formatting differences such as:

- line breaks in different places
- repeated page headings
- spacing differences between words
- slight text joining from PDF extraction
- page-level document structure instead of row-level records

These minor variations are expected and acceptable for this stage.

The purpose of the PDF ingestion stage is not to create a perfect copy of the XLSX data.

The purpose is to demonstrate how a secondary document-style school source can be extracted and prepared for later retrieval testing.

## Stage Outcome

Stage 4 was completed successfully.

The PDF ingestion pipeline extracted text from:

`data/source/school_course_catalog_synthetic.pdf`

The processed output was saved to:

`data/processed/course_catalog_pdf_text.json`

The ingestion confirmed:

- the PDF source file exists
- 4 PDF pages were extracted
- 9,590 text characters were extracted
- page-level text was preserved
- combined document text was created
- the PDF is ready for later document-style retrieval testing

The XLSX file remains the primary structured source for course records.

The PDF file remains the secondary document-style source for comparison and future RAG context testing.

## Next Stage

The next stage will focus on text preparation and chunking.

In Stage 5, the project will prepare course catalog records for embedding by creating clean searchable text from the processed XLSX records.

The prepared text will later be stored in the ChromaDB `course_catalog` collection.