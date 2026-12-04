# PDF Extraction Guide for Deep-Read Skill

## Overview

The deep-read skill needs to extract text from PDFs before systematic analysis. Ana Agent uses a Python-based extraction pipeline with automatic fallback methods.

## Prerequisites

**Python environment must be set up:**
```bash
# From ana_agent directory
python3 -m venv env
./env/bin/pip install pypdf pymupdf pdfplumber
```

This installs three PDF libraries with different strengths:
- **pdfplumber** — best layout preservation, table extraction
- **pymupdf** — fast, handles complex PDFs
- **pypdf** — pure Python, works everywhere

## Extraction Script

**Location:** `scripts/extract_pdf_text.py`

**Usage in deep-read workflow:**

### Step 1: Extract PDF to text file
```bash
./env/bin/python scripts/extract_pdf_text.py papers/raw/<paper>.pdf -o papers/raw/<paper>.txt
```

### Step 2: Read extracted text
Use Claude's `Read` tool on the `.txt` file (not the PDF):
```
Read papers/raw/<paper>.txt
```

### Step 3: Proceed with deep-read analysis
Follow the instructions.md procedure on the extracted text.

## Automatic Fallback

The script tries methods in order until one succeeds:
1. pdfplumber (best quality)
2. pymupdf (fastest)
3. pypdf (most compatible)

If all fail, the script reports the error.

## Manual Method Selection

If a specific PDF has issues, try methods individually:
```bash
# Try pdfplumber specifically
./env/bin/python scripts/extract_pdf_text.py papers/raw/<paper>.pdf --method pdfplumber

# Try pymupdf
./env/bin/python scripts/extract_pdf_text.py papers/raw/<paper>.pdf --method pymupdf

# Try pypdf
./env/bin/python scripts/extract_pdf_text.py papers/raw/<paper>.pdf --method pypdf
```

## Output Format

Extracted text includes page markers:
```
=== Page 1 ===
[text from page 1]

=== Page 2 ===
[text from page 2]
```

This helps cite specific pages in the deep-read notes.

## Troubleshooting

**If extraction fails:**
1. Check PDF is not encrypted/password-protected
2. Try manual method selection (see above)
3. Check PDF is not scanned images (needs OCR, not supported)
4. Verify Python environment is activated and libraries installed

**If text is garbled:**
- pdfplumber usually handles layout best
- Try `--method pymupdf` for simpler extraction
- Some complex layouts may need manual review

## Integration with Deep-Read Skill

**Recommended workflow modification:**

When invoking the deep-read skill on a PDF:

1. **Before skill invocation:**
   ```bash
   ./env/bin/python scripts/extract_pdf_text.py papers/raw/<paper>.pdf -o papers/raw/<paper>.txt
   ```

2. **Skill operates on extracted text:**
   ```
   /ana_agent:deep-read-template papers/raw/<paper>.txt
   ```

3. **Or automate in skill instructions:**
   Add preprocessing step to instructions.md that runs extraction script first.

## Why Not Use Claude's Built-in PDF Reading?

Claude Code's `Read` tool for PDFs requires external dependencies (poppler-utils, pdftopm) that may not be installed. The Python-based approach:
- **Self-contained:** All deps in `env/`
- **Reliable:** Three fallback methods
- **Portable:** Works on any system with Python
- **Extractable:** Can be run standalone or automated
