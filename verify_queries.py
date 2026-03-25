from query_examples import VERIFIED_QUERIES
from query import boolean_query, extract_query_terms
from indexing import build_inverted_index

idx_sw = build_inverted_index(True)

print("=== QUERY EXAMPLES VERIFICATION ===\n")

for i, q in enumerate(VERIFIED_QUERIES, 1):
    query_str = q["query"]
    expected = set(q["expected_docs"])
    
    result, _ = boolean_query(query_str, idx_sw)
    actual = set(result)
    
    status = "PASS" if actual == expected else "FAIL"
    print(f"{i:2}. {status} | {query_str}")
    if actual != expected:
        print(f"    Expected: {expected}, Got: {actual}")

print(f"\nTotal queries: {len(VERIFIED_QUERIES)}")
