# ══════════════════════════════════════════════════════════════
# TAB 1 – DOKUMEN (Document List & Metrics)
# ══════════════════════════════════════════════════════════════

import streamlit as st
from config import DOCUMENTS
from helpers import tokenize, remove_stopwords, get_domain


def render_tab_dokumen():
    """Render Tab 1 - Dokumen"""
    st.subheader("Daftar Dokumen")
    st.write("Lima artikel asli yang digunakan sebagai koleksi dokumen dalam sistem ini.")

    for doc_id, doc in DOCUMENTS.items():
        domain = get_domain(doc["url"])
        with st.expander(f"**{doc_id}** — {doc['judul']}", expanded=False):
            col_info, col_teks = st.columns([1, 3])
            with col_info:
                st.markdown(f"**Sumber:** {doc['sumber']}")
                # Hanya tampilkan domain, bukan full URL
                st.markdown(f"**Domain:** `{domain}`")
                raw_tokens = tokenize(doc["teks"])
                filt_tokens = remove_stopwords(raw_tokens)
                # Stemming
                from helpers import apply_stemming
                stemmed_tokens = apply_stemming(raw_tokens)
                stemmed_unique = len(set(stemmed_tokens))
                st.metric("Token mentah",                len(raw_tokens))
                st.metric("Token setelah SW removal",    len(filt_tokens))
                st.metric("Token setelah Stemming",      len(stemmed_tokens))
                st.metric("Token Unik (Stemmed)",        stemmed_unique)
            with col_teks:
                st.markdown("**Isi Teks:**")
                st.write(doc["teks"])
