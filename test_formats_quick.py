#!/usr/bin/env python3
"""Quick test untuk menampilkan format baru Inverted Index dan Incidence Matrix"""

import os
import sys
from pathlib import Path

# Fix encoding untuk Windows
if sys.platform == 'win32':
    os.environ['PYTHONIOENCODING'] = 'utf-8'
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

parent_dir = Path(__file__).parent
sys.path.insert(0, str(parent_dir))

from config import DOC_IDS, DOCUMENTS
from indexing import build_inverted_index_versi_a, build_incidence_matrix
from terminal.cli_utils import display_inverted_index, display_inverted_index_simple, display_incidence_matrix, Colors

print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*50}")
print(f"TESTING NEW DISPLAY FORMATS")
print(f"{'='*50}{Colors.END}\n")

idx = build_inverted_index_versi_a()
matrix = build_incidence_matrix(idx)

# Test Inverted Index Format (akademis)
print(f"\n{Colors.BOLD}{Colors.BLUE}TEST 1: INVERTED INDEX - FORMAT AKADEMIS{Colors.END}\n")
display_inverted_index(idx, DOCUMENTS, DOC_IDS, limit=12)

# Test Inverted Index Simple
print(f"\n{Colors.BOLD}{Colors.BLUE}TEST 2: INVERTED INDEX - FORMAT SEDERHANA{Colors.END}\n")
display_inverted_index_simple(idx, DOC_IDS, limit=10)

# Test Incidence Matrix
print(f"\n{Colors.BOLD}{Colors.BLUE}TEST 3: INCIDENCE MATRIX{Colors.END}\n")
display_incidence_matrix(matrix, limit=8)

print(f"{Colors.BOLD}{Colors.GREEN}ALL FORMATS WORKING!{Colors.END}\n")
