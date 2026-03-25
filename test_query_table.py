#!/usr/bin/env python3
"""Quick test for query results table format"""

import sys
from pathlib import Path

# Add parent directory to path
parent_dir = Path(__file__).parent.parent
sys.path.insert(0, str(parent_dir))

from config import DOC_IDS, DOCUMENTS
from indexing import build_inverted_index_versi_a
from query import boolean_query
from helpers import stem_with_sastrawi
from cli_utils import display_boolean_query_result

print("="*100)
print("Test Query Results Table Format")
print("="*100)

# Build index
print("\nMembangun VERSI A index...")
idx_a = build_inverted_index_versi_a()
print(f"Index berhasil dibangun!\n")

# Test query
query = "amerika AND tesla"
print(f"Testing query: {query}\n")

# Stem query
query_stemmed = " ".join([stem_with_sastrawi(t) if t.upper() not in ["AND", "OR", "NOT"] else t.upper() 
                          for t in query.split()])

# Evaluate query
try:
    results, steps = boolean_query(query_stemmed, idx_a)
    display_boolean_query_result(query_stemmed, results, steps, DOCUMENTS, DOC_IDS)
except Exception as e:
    print(f"Error: {str(e)}")
