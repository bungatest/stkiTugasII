#!/usr/bin/env python3
"""Test script untuk menampilkan Inverted Index dan Incidence Matrix dengan format baru"""

import sys
from pathlib import Path

# Add parent directory to path
parent_dir = Path(__file__).parent
sys.path.insert(0, str(parent_dir))

from config import DOC_IDS, DOCUMENTS
from indexing import build_inverted_index_versi_a, build_inverted_index_versi_b, build_incidence_matrix
from terminal.cli_utils import display_inverted_index, display_inverted_index_simple, display_incidence_matrix, Colors

print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.END}")
print(f"{Colors.BOLD}{Colors.BLUE}TESTING NEW DISPLAY FORMATS{Colors.END}")
print(f"{Colors.BOLD}{Colors.BLUE}{'='*70}{Colors.END}\n")

# Build indices
print("Building indices...")
idx_a = build_inverted_index_versi_a()
idx_b = build_inverted_index_versi_b()
matrix = build_incidence_matrix(idx_a)

print_success = lambda msg: print(f"{Colors.GREEN}{msg}{Colors.END}")
print_success("Indices built successfully!\n")

# Test 1: Display Inverted Index (format akademis)
print(f"\n{Colors.BOLD}TEST 1: INVERTED INDEX - FORMAT AKADEMIS{Colors.END}")
print(f"{Colors.BOLD}{'-'*70}{Colors.END}")
display_inverted_index(idx_a, DOCUMENTS, DOC_IDS, limit=15)

# Test 2: Display Inverted Index Simple
print(f"\n{Colors.BOLD}TEST 2: INVERTED INDEX - FORMAT SEDERHANA{Colors.END}")
print(f"{Colors.BOLD}{'-'*70}{Colors.END}")
display_inverted_index_simple(idx_a, DOC_IDS, limit=12)

# Test 3: Display Incidence Matrix
print(f"\n{Colors.BOLD}TEST 3: INCIDENCE MATRIX{Colors.END}")
print(f"{Colors.BOLD}{'-'*70}{Colors.END}")
display_incidence_matrix(matrix, limit=10)

print(f"\n{Colors.GREEN}{'='*70}")
print(f"ALL FORMATS DISPLAYED SUCCESSFULLY!")
print(f"{'='*70}{Colors.END}\n")
