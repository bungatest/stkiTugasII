# ══════════════════════════════════════════════════════════════
# MAIN - IR System Streamlit App
# ══════════════════════════════════════════════════════════════

import streamlit as st
from config import DOC_IDS
from indexing import (
    build_inverted_index,
    build_all_vocab_with_df,
    get_all_index_terms,
    get_all_matrix_terms,
    get_all_vocab_terms,
    get_doc_options_pp,
)
from tabs.tab_dokumen import render_tab_dokumen
from tabs.tab_preprocessing import render_tab_preprocessing
from tabs.tab_inverted_index import render_tab_inverted_index
from tabs.tab_incidence_matrix import render_tab_incidence_matrix
from tabs.tab_boolean_query import render_tab_boolean_query


# ══════════════════════════════════════════════════════════════
# PAGE CONFIG
# ══════════════════════════════════════════════════════════════
st.set_page_config(page_title="IR System - Kendaraan Listrik", layout="wide")


# ══════════════════════════════════════════════════════════════
# PRECOMPUTATION (Cached)
# ══════════════════════════════════════════════════════════════
# All precomputation is cached — built once, reused across all reruns
idx_sw    = build_inverted_index(True)   # dengan stopword removal
idx_nosw  = build_inverted_index(False)  # tanpa stopword removal

# Pre-populate all cached lookups on app startup
vocab_info = build_all_vocab_with_df()
all_idx_terms = get_all_index_terms()
all_mat_terms = get_all_matrix_terms()
all_vocab = get_all_vocab_terms()
DOC_OPTIONS_PP = get_doc_options_pp()


# ══════════════════════════════════════════════════════════════
# HEADER
# ══════════════════════════════════════════════════════════════
c1, c2, c3 = st.columns(3)
c1.metric("Jumlah Dokumen",         len(DOC_IDS))
c2.metric("Term Unik (dengan SW)",  len(idx_sw))
c3.metric("Term Unik (tanpa SW)",   len(idx_nosw))

st.divider()


# ══════════════════════════════════════════════════════════════
# TABS
# ══════════════════════════════════════════════════════════════
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Dokumen",
    "Pre-processing",
    "Inverted Index",
    "Incidence Matrix",
    "Boolean Query",
])

with tab1:
    render_tab_dokumen()

with tab2:
    render_tab_preprocessing()

with tab3:
    render_tab_inverted_index()

with tab4:
    render_tab_incidence_matrix()

with tab5:
    render_tab_boolean_query()
