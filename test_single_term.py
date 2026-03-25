#!/usr/bin/env python3
"""Quick test of single term viewer"""

import sys
from pathlib import Path

# Add parent directory to path
parent_dir = Path(__file__).parent.parent
sys.path.insert(0, str(parent_dir))

from indexing import build_inverted_index_versi_a, build_inverted_index_versi_b
from terminal.single_term_viewer import display_single_term_details

print("Building indices...")
idx_a = build_inverted_index_versi_a()
idx_b = build_inverted_index_versi_b()
print("Done!\n")

# Test dengan beberapa terms
test_terms = ["energi", "baterai", "listrik"]

for term in test_terms:
    display_single_term_details(term, idx_a, idx_b)
    print("\n")
