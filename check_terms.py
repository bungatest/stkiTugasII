from indexing import build_inverted_index
from config import DOC_IDS, DOCUMENTS

# Build index with stopword removal
idx = build_inverted_index(True)

# Print all available terms and which docs they appear in
print('=== AVAILABLE TERMS (Versi A - With Stopword Removal) ===')
terms = sorted(idx.keys())
print(f'Total unique terms: {len(terms)}\n')

# Check specific query terms
query_terms = [
    'baterai', 'tesla', 'lingkungan', 'emisi', 'polusi', 'nikel', 'lithium',
    'infrastruktur', 'teknologi', 'pln', 'spklu', 'pemerintah', 'target',
    'indonesia', '2030', 'kobalt'
]

print('=== QUERY TERMS CHECK ===')
for term in query_terms:
    if term in idx:
        docs = sorted(list(idx[term].keys()))
        print(f'{term: <15} → {docs}')
    else:
        print(f'{term: <15} → NOT FOUND')
