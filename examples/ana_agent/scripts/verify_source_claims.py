#!/usr/bin/env python3
"""
Verify that claims in source notes are supported by the original paper text.

Extracts factual claims from wiki/sources/<paper>.md and verifies them
against papers/raw/<paper>.txt to catch hallucinations.

Usage:
    python scripts/verify_source_claims.py wiki/sources/Paper.md papers/raw/Paper.txt
    python scripts/verify_source_claims.py wiki/sources/Paper.md  # Auto-finds .txt

Exit codes:
    0 - All claims verified
    1 - Unsupported claims found
    2 - Error (file not found, etc.)
"""

import sys
import re
from pathlib import Path
from typing import List, Dict, Tuple
from difflib import SequenceMatcher

# Verification strictness
EXACT_MATCH_THRESHOLD = 0.95  # For fuzzy string matching
KEYWORD_MATCH_MIN = 0.7       # Minimum keyword overlap ratio

class Claim:
    """A factual claim extracted from source note."""
    def __init__(self, text: str, claim_type: str, line_num: int):
        self.text = text
        self.claim_type = claim_type  # 'definition', 'metric', 'quote', etc.
        self.line_num = line_num
        self.verified = False
        self.evidence = None
        self.confidence = 0.0

def extract_claims(source_note: str) -> List[Claim]:
    """Extract verifiable factual claims from source note."""
    claims = []
    lines = source_note.split('\n')

    for i, line in enumerate(lines, 1):
        line = line.strip()
        if not line or line.startswith('#') or line.startswith('**Tags'):
            continue

        # Pattern 1: Definitions with = or —
        # e.g., "AERIS = Accelerated Research..."
        # e.g., "Concept drift — distribution shift where..."
        if '=' in line or '—' in line:
            # Extract the definition part
            if '=' in line:
                match = re.search(r'([A-Z][A-Za-z0-9\s]+)\s*=\s*(.+)', line)
                if match:
                    term, definition = match.groups()
                    claims.append(Claim(
                        f"{term.strip()} = {definition.strip()}",
                        'definition',
                        i
                    ))
            elif '—' in line and not line.startswith('-'):
                # Skip list items starting with dash
                match = re.search(r'\*\*([^*]+)\*\*\s*—\s*(.+)', line)
                if match:
                    term, definition = match.groups()
                    claims.append(Claim(
                        f"{term.strip()} — {definition.strip()}",
                        'definition',
                        i
                    ))

        # Pattern 2: Numeric metrics and results
        # e.g., "14% → 6%", "100% detection", "1.2-1.5x improvement"
        metric_patterns = [
            r'\d+%\s*→\s*\d+%',  # percentage changes
            r'\d+%\s+\w+',        # percentage with word
            r'\d+\.?\d*x\s+\w+',  # multiplier (1.5x improvement)
            r'\d+/\d+',           # ratios (27/30)
        ]
        for pattern in metric_patterns:
            matches = re.findall(pattern, line)
            for match in matches:
                # Get surrounding context (up to 50 chars each side)
                idx = line.find(match)
                start = max(0, idx - 50)
                end = min(len(line), idx + len(match) + 50)
                context = line[start:end].strip()
                claims.append(Claim(
                    context,
                    'metric',
                    i
                ))

        # Pattern 3: Quoted text (in quotes)
        quote_match = re.search(r'"([^"]{20,})"', line)
        if quote_match:
            claims.append(Claim(
                quote_match.group(1),
                'quote',
                i
            ))

        # Pattern 4: Acronym expansions specifically
        # Look for patterns like "ABC (Full Name)" or "ABC = Full Name"
        acronym_match = re.search(r'\b([A-Z]{2,})\s*[=(]\s*([A-Z][^)]+)[)]?', line)
        if acronym_match:
            acronym, expansion = acronym_match.groups()
            claims.append(Claim(
                f"{acronym} = {expansion.strip()}",
                'acronym',
                i
            ))

    return claims

def normalize_text(text: str) -> str:
    """Normalize text for comparison."""
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    # Remove hyphens at line breaks
    text = text.replace('- ', '')
    # Lowercase for case-insensitive comparison
    return text.lower().strip()

def fuzzy_match(claim_text: str, pdf_text: str) -> float:
    """Return similarity ratio between claim and PDF text."""
    claim_norm = normalize_text(claim_text)
    pdf_norm = normalize_text(pdf_text)

    # Check if claim appears as substring
    if claim_norm in pdf_norm:
        return 1.0

    # Use sequence matcher for fuzzy matching
    matcher = SequenceMatcher(None, claim_norm, pdf_norm)
    return matcher.ratio()

def search_claim_in_pdf(claim: Claim, pdf_text: str) -> Tuple[bool, str, float]:
    """
    Search for claim in PDF text.

    Returns:
        (verified, evidence, confidence)
    """
    claim_norm = normalize_text(claim.text)
    pdf_norm = normalize_text(pdf_text)

    # Strategy 1: Exact substring match
    if claim_norm in pdf_norm:
        # Find context around match
        idx = pdf_norm.find(claim_norm)
        start = max(0, idx - 100)
        end = min(len(pdf_text), idx + len(claim.text) + 100)
        evidence = pdf_text[start:end].strip()
        return True, evidence, 1.0

    # Strategy 2: Extract keywords and check if most appear
    # For acronyms, check if acronym and expansion both appear
    if claim.claim_type == 'acronym':
        # Extract acronym and expansion
        match = re.search(r'([A-Z]{2,})\s*=\s*(.+)', claim.text)
        if match:
            acronym, expansion = match.groups()
            acronym_norm = normalize_text(acronym)
            expansion_norm = normalize_text(expansion)

            # Check if acronym appears in PDF
            if acronym_norm not in pdf_norm:
                return False, "Acronym not found in PDF", 0.0

            # Check if expansion appears near acronym
            # Search in windows around acronym occurrences
            pdf_lines = pdf_text.split('\n')
            for i, line in enumerate(pdf_lines):
                if acronym.upper() in line.upper():
                    # Check surrounding lines (5 before, 5 after)
                    window_start = max(0, i - 5)
                    window_end = min(len(pdf_lines), i + 6)
                    window = ' '.join(pdf_lines[window_start:window_end])
                    window_norm = normalize_text(window)

                    if expansion_norm in window_norm:
                        return True, window[:200], 0.9

            # Acronym found but expansion not nearby
            return False, f"Acronym '{acronym}' found but expansion not nearby", 0.3

    # Strategy 3: Keyword extraction and matching
    # Extract meaningful words (not stopwords)
    stopwords = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'from', 'is', 'was', 'are'}
    words = re.findall(r'\b\w{3,}\b', claim_norm)
    keywords = [w for w in words if w not in stopwords]

    if keywords:
        found_keywords = [kw for kw in keywords if kw in pdf_norm]
        keyword_ratio = len(found_keywords) / len(keywords)

        if keyword_ratio >= KEYWORD_MATCH_MIN:
            # Find best matching passage
            # Split PDF into sentences and score each
            sentences = re.split(r'[.!?]\s+', pdf_text)
            best_match = ""
            best_score = 0.0

            for sentence in sentences:
                score = fuzzy_match(claim.text, sentence)
                if score > best_score:
                    best_score = score
                    best_match = sentence

            if best_score >= EXACT_MATCH_THRESHOLD:
                return True, best_match[:300], best_score
            elif keyword_ratio >= 0.8:
                return True, best_match[:300], keyword_ratio

    # Not verified
    return False, "No matching text found", 0.0

def verify_claims(claims: List[Claim], pdf_text: str) -> Dict[str, List[Claim]]:
    """Verify all claims against PDF text."""
    verified = []
    unsupported = []
    paraphrased = []

    for claim in claims:
        is_verified, evidence, confidence = search_claim_in_pdf(claim, pdf_text)
        claim.verified = is_verified
        claim.evidence = evidence
        claim.confidence = confidence

        if confidence >= 0.95:
            verified.append(claim)
        elif confidence >= 0.6:
            paraphrased.append(claim)
        else:
            unsupported.append(claim)

    return {
        'verified': verified,
        'paraphrased': paraphrased,
        'unsupported': unsupported
    }

def print_report(results: Dict[str, List[Claim]], source_path: Path):
    """Print verification report."""
    print(f"\n{'='*80}")
    print(f"VERIFICATION REPORT: {source_path.name}")
    print(f"{'='*80}\n")

    total = sum(len(claims) for claims in results.values())
    print(f"Total claims checked: {total}\n")

    # Verified claims
    if results['verified']:
        print(f"✓ VERIFIED ({len(results['verified'])} claims)")
        print("-" * 80)
        for claim in results['verified'][:5]:  # Show first 5
            print(f"  Line {claim.line_num}: {claim.text[:70]}...")
            print(f"  Evidence: {claim.evidence[:100]}...")
            print(f"  Confidence: {claim.confidence:.2f}\n")
        if len(results['verified']) > 5:
            print(f"  ... and {len(results['verified']) - 5} more verified claims\n")

    # Paraphrased claims
    if results['paraphrased']:
        print(f"\n~ PARAPHRASED ({len(results['paraphrased'])} claims)")
        print("-" * 80)
        print("  These claims have similar but not exact matches in the PDF.\n")
        for claim in results['paraphrased']:
            print(f"  Line {claim.line_num}: {claim.text[:70]}...")
            print(f"  Best match: {claim.evidence[:100]}...")
            print(f"  Confidence: {claim.confidence:.2f}\n")

    # Unsupported claims
    if results['unsupported']:
        print(f"\n✗ UNSUPPORTED ({len(results['unsupported'])} claims)")
        print("-" * 80)
        print("  WARNING: These claims could not be verified in the PDF text.\n")
        for claim in results['unsupported']:
            print(f"  Line {claim.line_num} [{claim.claim_type}]: {claim.text}")
            print(f"  Reason: {claim.evidence}")
            print(f"  Confidence: {claim.confidence:.2f}\n")

    # Summary
    print("=" * 80)
    if not results['unsupported']:
        print("✓ VERIFICATION PASSED: All claims supported by PDF text")
        print("=" * 80)
        return 0
    else:
        print(f"✗ VERIFICATION FAILED: {len(results['unsupported'])} unsupported claims")
        print("ACTION REQUIRED: Review and fix unsupported claims")
        print("=" * 80)
        return 1

def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print("Usage: python scripts/verify_source_claims.py <source_note.md> [pdf_text.txt]")
        print()
        print("Examples:")
        print("  python scripts/verify_source_claims.py wiki/sources/Paper.md papers/raw/Paper.txt")
        print("  python scripts/verify_source_claims.py wiki/sources/Paper.md  # Auto-find .txt")
        sys.exit(2)

    source_path = Path(sys.argv[1])

    if not source_path.exists():
        print(f"Error: Source note not found: {source_path}")
        sys.exit(2)

    # Determine PDF text path
    if len(sys.argv) >= 3:
        pdf_path = Path(sys.argv[2])
    else:
        # Auto-find: replace .md with .txt and look in papers/raw/
        base_name = source_path.stem
        pdf_path = Path("papers/raw") / f"{base_name}.txt"

        # Try without extension change
        if not pdf_path.exists():
            # Look for any .txt with similar name
            raw_dir = Path("papers/raw")
            candidates = list(raw_dir.glob("*.txt"))
            # Try to match by paper name
            for candidate in candidates:
                if base_name.lower() in candidate.stem.lower():
                    pdf_path = candidate
                    break

    if not pdf_path.exists():
        print(f"Error: PDF text not found: {pdf_path}")
        print(f"Please extract PDF text first:")
        print(f"  ./env/bin/python scripts/extract_pdf_text.py <pdf_file>")
        sys.exit(2)

    print(f"Source note: {source_path}")
    print(f"PDF text: {pdf_path}")
    print()

    # Read files
    source_note = source_path.read_text(encoding='utf-8')
    pdf_text = pdf_path.read_text(encoding='utf-8')

    # Extract claims
    print("Extracting claims from source note...")
    claims = extract_claims(source_note)
    print(f"Found {len(claims)} factual claims to verify\n")

    if not claims:
        print("No verifiable claims found in source note.")
        sys.exit(0)

    # Verify claims
    print("Verifying claims against PDF text...")
    results = verify_claims(claims, pdf_text)

    # Print report
    exit_code = print_report(results, source_path)
    sys.exit(exit_code)

if __name__ == "__main__":
    main()
