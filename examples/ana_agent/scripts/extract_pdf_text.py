#!/usr/bin/env python3
"""
Extract text from PDF files using multiple fallback methods.
"""

import sys
import argparse
from pathlib import Path

def extract_with_pdfplumber(pdf_path):
    """Primary method: pdfplumber (best layout preservation)"""
    import pdfplumber

    text_parts = []
    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, 1):
            text = page.extract_text()
            if text:
                text_parts.append(f"=== Page {page_num} ===\n{text}\n")

    return "\n".join(text_parts)

def extract_with_pymupdf(pdf_path):
    """Fallback method: PyMuPDF/fitz (fast, reliable)"""
    import fitz  # PyMuPDF

    text_parts = []
    doc = fitz.open(pdf_path)

    for page_num, page in enumerate(doc, 1):
        text = page.get_text()
        if text:
            text_parts.append(f"=== Page {page_num} ===\n{text}\n")

    doc.close()
    return "\n".join(text_parts)

def extract_with_pypdf(pdf_path):
    """Fallback method: pypdf (pure Python)"""
    from pypdf import PdfReader

    text_parts = []
    reader = PdfReader(pdf_path)

    for page_num, page in enumerate(reader.pages, 1):
        text = page.extract_text()
        if text:
            text_parts.append(f"=== Page {page_num} ===\n{text}\n")

    return "\n".join(text_parts)

def extract_pdf_text(pdf_path, method='auto'):
    """
    Extract text from PDF using specified method or auto-fallback.

    Args:
        pdf_path: Path to PDF file
        method: 'auto', 'pdfplumber', 'pymupdf', or 'pypdf'

    Returns:
        Extracted text as string
    """
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    methods = {
        'pdfplumber': extract_with_pdfplumber,
        'pymupdf': extract_with_pymupdf,
        'pypdf': extract_with_pypdf,
    }

    if method == 'auto':
        # Try methods in order of quality
        for method_name in ['pdfplumber', 'pymupdf', 'pypdf']:
            try:
                text = methods[method_name](pdf_path)
                if text.strip():
                    return text
            except Exception as e:
                print(f"Warning: {method_name} failed: {e}", file=sys.stderr)
                continue

        raise RuntimeError("All PDF extraction methods failed")

    elif method in methods:
        return methods[method](pdf_path)

    else:
        raise ValueError(f"Unknown method: {method}. Use 'auto', 'pdfplumber', 'pymupdf', or 'pypdf'")

def main():
    parser = argparse.ArgumentParser(description='Extract text from PDF files')
    parser.add_argument('pdf_path', help='Path to PDF file')
    parser.add_argument('--method', default='auto',
                       choices=['auto', 'pdfplumber', 'pymupdf', 'pypdf'],
                       help='Extraction method (default: auto)')
    parser.add_argument('--output', '-o', help='Output file (default: stdout)')
    parser.add_argument('--pages', help='Page range (e.g., 1-5 or 1,3,5)')

    args = parser.parse_args()

    try:
        text = extract_pdf_text(args.pdf_path, args.method)

        if args.output:
            Path(args.output).write_text(text, encoding='utf-8')
            print(f"Extracted text written to: {args.output}", file=sys.stderr)
        else:
            print(text)

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
