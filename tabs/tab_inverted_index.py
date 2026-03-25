# ══════════════════════════════════════════════════════════════
# TAB 3 – INVERTED INDEX
# ══════════════════════════════════════════════════════════════

import streamlit as st
import pandas as pd
from config import DOCUMENTS, DOC_IDS
from helpers import fmt_inverted_list, fmt_posting
from indexing import build_inverted_index, get_all_index_terms


def render_tab_inverted_index():
    """Render Tab 3 - Inverted Index"""
    st.subheader("Inverted Index")
    st.write(
        "Setiap term dipetakan ke **daftar dokumen** yang mengandungnya, "
        "beserta **frekuensi** kemunculan dan **posisi** token. "
        "Format posting: `<doc_id, frekuensi, [posisi]>`"
    )

    # Pre-build indices
    idx_sw = build_inverted_index(True)
    idx_nosw = build_inverted_index(False)
    all_idx_terms = get_all_index_terms()

    st.markdown("**Filter Terms:**")
    
    # Create term options with version info
    all_terms_combined = sorted(set(list(idx_sw.keys()) + list(idx_nosw.keys())))
    
    def term_label(t):
        in_a = t in idx_sw
        in_b = t in idx_nosw
        versions = []
        if in_b:
            versions.append("B")
        if in_a:
            versions.append("A")
        version_str = f"[{','.join(versions)}]" if versions else "[?]"
        return f"{t}  {version_str}"
    
    # Initialize session state for filter
    if "idx_filt" not in st.session_state:
        st.session_state.idx_filt = []
    
    filt_terms = st.multiselect(
        "Select terms to display (A=With SW removal, B=Without SW removal):",
        options=all_terms_combined,
        format_func=term_label,
        key="idx_filt",
    )

    # Jika tidak ada yang dipilih, tampilkan semua
    terms_to_display = filt_terms if filt_terms else all_idx_terms
    
    # Preset buttons untuk quick selection dengan callbacks
    col_preset1, col_preset2, col_preset3, col_preset4 = st.columns(4)
    
    def set_all_terms():
        st.session_state.idx_filt = []
    
    def set_top_10():
        top_10 = sorted(idx_sw.items(), key=lambda x: sum(v["freq"] for v in x[1].values()), reverse=True)[:10]
        st.session_state.idx_filt = [t[0] for t in top_10]
    
    def set_energy_terms():
        energy_terms = [t for t in all_idx_terms if any(x in t.lower() for x in ["baterai", "listrik", "energi", "charger"])]
        st.session_state.idx_filt = energy_terms
    
    def clear_filter():
        st.session_state.idx_filt = []
    
    with col_preset1:
        st.button("Lihat Semua", key="idx_preset_all", use_container_width=True, on_click=set_all_terms)
    with col_preset2:
        st.button("Top 10 Frequent", key="idx_preset_top10", use_container_width=True, on_click=set_top_10)
    with col_preset3:
        st.button("Baterai & Listrik", key="idx_preset_energy", use_container_width=True, on_click=set_energy_terms)
    with col_preset4:
        st.button("Clear", key="idx_preset_clear", use_container_width=True, on_click=clear_filter)

    # ── Tabel index side-by-side ──
    col_a3, col_b3 = st.columns(2)

    def build_index_df(index, terms_list):
        rows = []
        for term, postings in sorted(index.items()):
            # Tampilkan hanya term yang ada di terms_list
            if term not in terms_list:
                continue
            rows.append({
                "Term":          term,
                "df (# dok)":    len(postings),
                "Inverted List": fmt_inverted_list(postings),
            })
        return pd.DataFrame(rows)

    with col_a3:
        st.markdown("#### Versi A — Dengan Stopword Removal")
        st.caption(f"Total term unik: **{len(idx_sw)}**")
        df_a3 = build_index_df(idx_sw, terms_to_display)
        if df_a3.empty:
            st.warning("No matching terms.")
        else:
            st.dataframe(df_a3, use_container_width=True, height=460)
            st.caption(f"Showing {len(df_a3)} terms")

    with col_b3:
        st.markdown("#### Versi B — Tanpa Stopword Removal")
        st.caption(f"Total term unik: **{len(idx_nosw)}**")
        df_b3 = build_index_df(idx_nosw, terms_to_display)
        if df_b3.empty:
            st.warning("No matching terms.")
        else:
            st.dataframe(df_b3, use_container_width=True, height=460)
            st.caption(f"Showing {len(df_b3)} terms")

    st.divider()

    # ── DETAIL SATU TERM ──
    st.markdown("### Single Term Details")
    st.write(
        "Select one term to see complete posting list per document "
        "— including frequency, position, and text preview."
    )

    # Gabungkan semua term dari kedua versi untuk dropdown
    all_terms = sorted(set(list(idx_sw.keys()) + list(idx_nosw.keys())))
    
    # Create dropdown options with version info
    def term_option(t):
        in_a = t in idx_sw
        in_b = t in idx_nosw
        versions = []
        if in_b:
            versions.append("B")
        if in_a:
            versions.append("A")
        version_str = f"[{','.join(versions)}]" if versions else "[?]"
        return f"{t}  {version_str}"
    
    default_idx = all_terms.index("baterai") if "baterai" in all_terms else 0

    # Dropdown with version info
    term_sel = st.selectbox(
        "Select term (A=With SW removal, B=Without SW removal):",
        options=all_terms,
        index=default_idx,
        format_func=term_option,
        key="idx_detail_term",
    )

    col_d_a, col_d_b = st.columns(2)

    def render_term_detail(col, index, versi_label):
        with col:
            st.markdown(f"**{versi_label}**")

            if term_sel not in index:
                st.info(
                    f"Term `{term_sel}` not found in this version "
                    f"(possibly removed as stopword)."
                )
                return

            postings = index[term_sel]
            n_docs   = len(postings)

            # Ringkasan
            st.success(
                f"Term **`{term_sel}`** found in **{n_docs}** documents"
            )

            # Inverted list lengkap
            st.markdown("**Inverted List:**")
            st.code(fmt_inverted_list(postings), language=None)

            # Tabel per dokumen
            st.markdown("**Posting per Document:**")
            rows = []
            for doc_id in DOC_IDS:
                if doc_id in postings:
                    p = postings[doc_id]
                    rows.append({
                        "Document":       doc_id,
                        "Title":         DOCUMENTS[doc_id]["judul"],
                        "Frequency":     p["freq"],
                        "Token Position":  str(p["positions"]),
                        "Posting Entry": fmt_posting(doc_id, p["freq"], p["positions"]),
                    })
                else:
                    rows.append({
                        "Document":       doc_id,
                        "Title":         DOCUMENTS[doc_id]["judul"],
                        "Frequency":     0,
                        "Token Position":  "—",
                        "Posting Entry": f"(not in {doc_id})",
                    })

            df_detail = pd.DataFrame(rows)
            st.dataframe(df_detail, use_container_width=True, hide_index=True)

            # Preview per dokumen yang mengandung term
            st.markdown("**Document Context Preview:**")
            found_any = False
            for doc_id in DOC_IDS:
                if doc_id not in postings:
                    continue
                found_any = True
                p    = postings[doc_id]
                doc  = DOCUMENTS[doc_id]
                with st.container(border=True):
                    st.markdown(
                        f"**{doc_id}** — {doc['judul']}  \n"
                        f"Frequency: **{p['freq']}**  |  "
                        f"Positions: `{p['positions'][:10]}{'...' if len(p['positions']) > 10 else ''}`"
                    )
                    # Highlight term dalam preview
                    preview = doc["teks"][:600]
                    highlighted = preview.replace(
                        term_sel,
                        f'<mark style="background:#e67700;color:white;'
                        f'padding:1px 5px;border-radius:4px;font-weight:bold">{term_sel}</mark>',
                    )
                    st.markdown(highlighted + "...", unsafe_allow_html=True)
            if not found_any:
                st.info("Term not found in any document.")

    render_term_detail(col_d_a, idx_sw,   "Versi A — Dengan Stopword Removal")
    render_term_detail(col_d_b, idx_nosw, "Versi B — Tanpa Stopword Removal")
