#!/usr/bin/env python
"""Verify that query example terms exist in the stemmed index"""

from config import DOC_IDS, DOCUMENTS
from indexing import build_inverted_index
from query import boolean_query, extract_query_terms

# Build indices
idx_sw = build_inverted_index(True)   # with stemming
idx_nosw = build_inverted_index(False) # without stemming

print("=" * 60)
print("INDEX VERIFICATION")
print("=" * 60)
print(f"Total unique terms (with stemming): {len(idx_sw)}")
print(f"Total unique terms (no stemming): {len(idx_nosw)}")
print(f"Total documents: {len(DOC_IDS)}")

# Check specific query terms
test_terms = ['baterai', 'tesla', 'nikel', 'listrik', 'emisi', 'polusi', 
              'infrastruktur', 'pemerintah', 'target', '2030']
print("\n" + "=" * 60)
print("QUERY TERMS AVAILABILITY (with stemming)")
print("=" * 60)
for t in test_terms:
    docs = list(idx_sw.get(t, {}).keys())
    status = "OK" if docs else "XX"
    print(f"{status}  {t:15} -> {sorted(docs) if docs else 'NOT FOUND'}")

# Test a simple query
print("\n" + "=" * 60)
print("SAMPLE QUERY TEST")
print("=" * 60)
test_query = "baterai AND tesla"
result, steps = boolean_query(test_query, idx_sw)
print(f"Query: {test_query}")
print(f"Result: {sorted(result)}")
print(f"Expected: ['doc1', 'doc2', 'doc3']")
print(f"Match: {sorted(result) == ['doc1', 'doc2', 'doc3']}")

print("\nOK Index verification complete!")
