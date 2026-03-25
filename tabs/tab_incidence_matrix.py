# ══════════════════════════════════════════════════════════════
# TAB 4 – INCIDENCE MATRIX (Enhanced)
# ══════════════════════════════════════════════════════════════

import streamlit as st
import pandas as pd
from config import DOC_IDS
from indexing import build_inverted_index, build_incidence_matrix, get_all_matrix_terms


def render_tab_incidence_matrix():
    """Render Tab 4 - Incidence Matrix"""
    st.subheader("Term-Document Incidence Matrix")
    st.write(
        "**Incidence Matrix** adalah tabel biner yang menunjukkan kehadiran setiap term di setiap dokumen. "
        "Nilai **1** = term muncul di dokumen tersebut, **0** = tidak muncul. "
        "Matriks ini adalah fondasi untuk Boolean Retrieval."
    )
    
    # Penjelasan singkat
    with st.expander("Learn: Incidence Matrix", expanded=False):
        st.markdown("""
        **Pengenalan:**
        - Representasi sederhana hubungan term-dokumen
        - Fondasi untuk operasi Boolean (AND, OR, NOT)
        - Efisien untuk corpus kecil hingga menengah
        
        **Struktur:**
        - **Baris** = setiap unique term/kata yang ada di collection
        - **Kolom** = setiap dokumen (doc1, doc2, ..., doc5)
        - **Sel** = 1 (term ditemukan) atau 0 (tidak ditemukan)
        
        **Operasi Boolean pada Matriks:**
        - **AND**: Irisan - kalikan baris element-wise
        - **OR**: Gabungan - max per element
        - **NOT**: Komplemen - balik 1→0, 0→1
        """)

    # Pre-build indices and matrices
    idx_sw = build_inverted_index(True)
    idx_nosw = build_inverted_index(False)
    mat_sw = build_incidence_matrix(idx_sw)
    mat_nosw = build_incidence_matrix(idx_nosw)
    all_mat_terms = get_all_matrix_terms()

    st.markdown("**Filter terms:**")
    filt_mats = st.multiselect(
        "Select terms to display:",
        options=all_mat_terms,
        default=[],
        key="mat_filt",
    )

    # Jika tidak ada yang dipilih, tampilkan semua
    terms_mat_display = filt_mats if filt_mats else all_mat_terms

    col_m_a, col_m_b = st.columns(2)

    def render_matrix(col, matrix, label, n_terms):
        with col:
            st.markdown(f"**{label}**")
            st.caption(f"Total terms: {n_terms}")

            dm = matrix.copy()
            # Filter untuk term yang dipilih
            if terms_mat_display:
                dm = dm.loc[dm.index.isin(terms_mat_display)]

            if dm.empty:
                st.warning("No matching terms.")
                return

            def style_cell(v):
                if v == 1:
                    return (
                        "background-color:#DBEAFE;color:#000000;font-weight:bold;font-size:16px;"
                        "text-align:center;padding:8px;border:1px solid #93C5FD;"
                    )
                return (
                    "background-color:#F9FAFB;color:#000000;font-weight:bold;font-size:16px;"
                    "text-align:center;padding:8px;border:1px solid #E5E7EB;"
                )

            styled_df = dm.style.map(style_cell)
            st.dataframe(styled_df, use_container_width=True, height=500)

            # Statistik
            tot1  = int(dm.values.sum())
            totc  = len(dm) * len(DOC_IDS)
            spars = (1 - tot1 / totc) * 100 if totc > 0 else 0
            
            st.markdown("**Statistics:**")
            s1, s2, s3 = col.columns(3)
            s1.metric("Cells = 1", tot1, help="Number of cells with value 1")
            s2.metric("Cells = 0", totc - tot1, help="Number of cells with value 0")
            s3.metric("Sparsity", f"{spars:.1f}%", help="Matrix sparsity level")

    render_matrix(col_m_a, mat_sw,   "Version A (With Stopword Removal)",  len(idx_sw))
    render_matrix(col_m_b, mat_nosw, "Version B (Without Stopword Removal)",   len(idx_nosw))

    st.divider()

    st.markdown("### Unique Terms per Document")
    st.caption("How many unique terms exist in each document (Version A vs B)?")
    
    chart_rows = []
    for d in DOC_IDS:
        chart_rows.append({
            "Document":           d,
            "Version A":  int(mat_sw[d].sum()),
            "Version B": int(mat_nosw[d].sum()),
        })
    
    df_chart = pd.DataFrame(chart_rows).set_index("Document")
    st.bar_chart(df_chart, height=300)
    
    # Tabel detail
    st.markdown("**Details:**")
    st.dataframe(df_chart, use_container_width=True)

    st.divider()

    # Contoh representasi vektor untuk query
    st.markdown("### Example: Binary Vectors for Queries")
    st.caption("How is Incidence Matrix used for Boolean operations?")
    
    col_ex1, col_ex2 = st.columns(2)
    
    with col_ex1:
        st.markdown("**Query: `baterai AND Tesla`**")
        st.write("""
        1. Get vector for "baterai": `[1, 1, 1, 0, 0]`
        2. Get vector for "Tesla": `[1, 0, 1, 0, 1]`
        3. AND = element-wise multiplication:
           - `1 × 1 = 1` (doc1 )
           - `1 × 0 = 0` (doc2 )
           - `1 × 1 = 1` (doc3 )
           - `0 × 0 = 0` (doc4 )
           - `0 × 1 = 0` (doc5 )
        4. **Result:** `[1, 0, 1, 0, 0]` → **doc1, doc3**
        """)
    
    with col_ex2:
        st.markdown("**Query: `PLN OR infrastruktur`**")
        st.write("""
        1. Get vector for "PLN": `[0, 0, 0, 1, 1]`
        2. Get vector for "infrastruktur": `[1, 1, 1, 1, 1]`
        3. OR = element-wise max:
           - `max(0, 1) = 1` (doc1 )
           - `max(0, 1) = 1` (doc2 )
           - `max(0, 1) = 1` (doc3 )
           - `max(1, 1) = 1` (doc4 )
           - `max(1, 1) = 1` (doc5 )
        4. **Hasil:** `[1, 1, 1, 1, 1]` → **Semua dokumen**
        """)
    


