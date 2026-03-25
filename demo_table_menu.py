#!/usr/bin/env python3
"""Demo script untuk test table formatting dan menu options"""

import os
import sys
from pathlib import Path

if sys.platform == 'win32':
    os.environ['PYTHONIOENCODING'] = 'utf-8'
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

parent_dir = Path(__file__).parent.parent
sys.path.insert(0, str(parent_dir))

from config import DOC_IDS, DOCUMENTS
from indexing import build_inverted_index_versi_a
from query import boolean_query
from terminal.cli_utils import display_boolean_query_result, Colors

print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*85}{Colors.END}")
print(f"{Colors.BOLD}{Colors.BLUE}DEMO: IMPROVED TABLE FORMATTING + MENU OPTIONS{Colors.END}")
print(f"{Colors.BOLD}{Colors.BLUE}{'='*85}{Colors.END}\n")

# Build index
print("Building index...")
idx = build_inverted_index_versi_a()

# Test query
query = "upaya OR indonesia"
print(f"\nQuery: {Colors.CYAN}{query}{Colors.END}\n")

# Evaluate query
results, steps = boolean_query(query, idx)

# Display results
has_results = display_boolean_query_result(query, results, steps, DOCUMENTS, DOC_IDS)

# Demo: show what the menu would look like
if has_results:
    print("\n" + f"{Colors.BOLD}(Menu options would appear here){Colors.END}")
    print(f"{Colors.YELLOW}User dapat memilih:{Colors.END}")
    print(f"  1: Query baru (iterasi kembali ke input query)")
    print(f"  2: Kembali ke main menu")

print(f"\n{Colors.GREEN}DEMO SELESAI!{Colors.END}\n")
