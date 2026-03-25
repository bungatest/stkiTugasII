# ══════════════════════════════════════════════════════════════
# INDEXING - Build Inverted Index & Incidence Matrix
# ══════════════════════════════════════════════════════════════

import streamlit as st
import pandas as pd
from collections import defaultdict
from config import DOCUMENTS, DOC_IDS
from helpers import tokenize, remove_stopwords, stem_indonesian, stem_with_sastrawi


@st.cache_data
def get_document_tokens(doc_id: str) -> tuple:
    """Cache tokenization for each document. Returns (raw_tokens, sw_removed, stemmed, sw_and_stemmed)."""
    doc = DOCUMENTS[doc_id]
    raw_tokens = tokenize(doc["teks"])
    sw_removed_tokens = remove_stopwords(raw_tokens)
    stemmed_tokens = [stem_indonesian(t) for t in raw_tokens]
    sw_and_stemmed_tokens = [stem_indonesian(t) for t in sw_removed_tokens]
    return raw_tokens, sw_removed_tokens, stemmed_tokens, sw_and_stemmed_tokens


@st.cache_data
def build_inverted_index_versi_a() -> dict:
    """
    VERSI A: Build inverted index WITHOUT stopword removal BUT WITH Sastrawi stemming
    Raw tokens (no stopword filtering) + Sastrawi stemming
    """
    index = defaultdict(lambda: defaultdict(lambda: {"freq": 0, "positions": []}))
    for doc_id, doc in DOCUMENTS.items():
        raw_tokens = tokenize(doc["teks"])
        for pos, token in enumerate(raw_tokens):
            # No stopword removal - keep ALL tokens
            # Apply Sastrawi stemming
            stemmed_token = stem_with_sastrawi(token)
            
            index[stemmed_token][doc_id]["freq"] += 1
            index[stemmed_token][doc_id]["positions"].append(pos)
    return {term: dict(postings) for term, postings in index.items()}


@st.cache_data
def build_inverted_index_versi_b() -> dict:
    """
    VERSI B: Build inverted index WITH stopword removal + Sastrawi stemming
    """
    index = defaultdict(lambda: defaultdict(lambda: {"freq": 0, "positions": []}))
    for doc_id, doc in DOCUMENTS.items():
        raw_tokens = tokenize(doc["teks"])
        for pos, token in enumerate(raw_tokens):
            # Skip stopwords
            if token.lower() in __import__('config').STOPWORDS_ID:
                continue
            
            # Apply Sastrawi stemming
            stemmed_token = stem_with_sastrawi(token)
            
            index[stemmed_token][doc_id]["freq"] += 1
            index[stemmed_token][doc_id]["positions"].append(pos)
    return {term: dict(postings) for term, postings in index.items()}


@st.cache_data
def build_inverted_index(use_stopword: bool) -> dict:
    """
    Legacy function - kept for backward compatibility
    use_stopword=True -> VERSI B (with sastrawi)
    use_stopword=False -> VERSI A (no stopword)
    """
    if use_stopword:
        return build_inverted_index_versi_b()
    else:
        return build_inverted_index_versi_a()


@st.cache_data
def build_incidence_matrix(index: dict) -> pd.DataFrame:
    """Build term-document incidence matrix from inverted index."""
    terms = sorted(index.keys())
    rows = {term: {d: (1 if d in index[term] else 0) for d in DOC_IDS} for term in terms}
    df = pd.DataFrame(rows).T
    df.index.name = "Term"
    return df


@st.cache_data
def build_all_vocab_with_df():
    """Pre-compute vocabulary with document frequency for all dropdowns."""
    idx_sw   = build_inverted_index(True)
    idx_nosw = build_inverted_index(False)
    
    vocab = {}
    all_terms = set(list(idx_sw.keys()) + list(idx_nosw.keys()))
    for t in all_terms:
        df_sw   = len(idx_sw.get(t, {}))
        df_nosw = len(idx_nosw.get(t, {}))
        vocab[t] = {"df_sw": df_sw, "df_nosw": df_nosw}
    # Sort: df_sw desc → alphabetical
    return dict(sorted(vocab.items(), key=lambda x: (-x[1]["df_sw"], x[0])))


@st.cache_data
def get_all_index_terms():
    """Cache combined term list from both indices for Tab 3 dropdown."""
    idx_sw   = build_inverted_index(True)
    idx_nosw = build_inverted_index(False)
    return sorted(set(list(idx_sw.keys()) + list(idx_nosw.keys())))


@st.cache_data
def get_all_matrix_terms():
    """Cache combined term list from both matrices for Tab 4 dropdown."""
    idx_sw   = build_inverted_index(True)
    idx_nosw = build_inverted_index(False)
    mat_sw   = build_incidence_matrix(idx_sw)
    mat_nosw = build_incidence_matrix(idx_nosw)
    return sorted(set(list(mat_sw.index) + list(mat_nosw.index)))


@st.cache_data
def get_all_vocab_terms():
    """Cache all unique terms from both indices ordered by df_sw desc."""
    vocab_info = build_all_vocab_with_df()
    return list(vocab_info.keys())


@st.cache_data
def get_doc_options_pp():
    """Cache document options for pre-processing tab dropdown."""
    return {did: f"{did} — {DOCUMENTS[did]['judul']}" for did in DOC_IDS}
