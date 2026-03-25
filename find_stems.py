#!/usr/bin/env python
"""Find the actual stems of all terms in the index"""

from config import DOC_IDS, DOCUMENTS
from indexing import build_inverted_index
from helpers import stem_with_sastrawi

# Build index
idx_sw = build_inverted_index(True)

# Find all unique stems containing specific patterns
print("=" * 60)
print("SEARCHING FOR STEMMED VARIATIONS")
print("=" * 60)

patterns = ['emis', 'polis', 'infra', 'polu']

for pattern in patterns:
    print(f"\nTerms containing '{pattern}':")
    found = [t for t in idx_sw.keys() if pattern in t.lower()]
    if found:
        for term in sorted(found)[:5]:  # Show first 5
            print(f"  {term}")
    else:
        print(f"  (no matches)")

# Check what "emisi" becomes when stemmed
print("\n" + "=" * 60)
print("STEMMING TEST: Original -> Stemmed")
print("=" * 60)
test_words = ["emisi", "emisis", "emision", "polusi", "infrastruktur", "polusi"]
for word in test_words:
    stemmed = stem_with_sastrawi(word)
    print(f"  {word:20} -> {stemmed}")
