#!/usr/bin/env python3
"""Direct test of query results table formatting"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from config import DOCUMENTS, DOC_IDS
from indexing import build_inverted_index_versi_a
from query import boolean_query
from helpers import stem_with_sastrawi
from terminal.cli_utils import display_boolean_query_result

# Build index
idx_a = build_inverted_index_versi_a()

# Test query
query = "amerika AND tesla"
query_stemmed = " ".join([stem_with_sastrawi(t) if t.upper() not in ["AND", "OR", "NOT"] else t.upper() 
                          for t in query.split()])

results, steps = boolean_query(query_stemmed, idx_a)
display_boolean_query_result(query_stemmed, results, steps, DOCUMENTS, DOC_IDS)
