# ══════════════════════════════════════════════════════════════
# TAB 5 – BOOLEAN QUERY BUILDER & EVALUATOR
# ══════════════════════════════════════════════════════════════

import streamlit as st
import pandas as pd
from config import DOCUMENTS, DOC_IDS
from indexing import build_inverted_index, build_all_vocab_with_df, get_all_vocab_terms
from query import tokenize_query, extract_query_terms, boolean_query, validate_query_tokens
from helpers import fmt_posting, get_domain
from query_examples import VERIFIED_QUERIES, get_all_queries
from ui_helpers import COLORS, flowbite_icon, badge_operator, alert_box


def render_tab_boolean_query():
    """Render Tab 5 - Boolean Query Builder"""
    st.subheader("Boolean Query Builder & Evaluator")
    
    tab_examples, tab_builder = st.tabs(["Query Examples", "Query Builder"])

    # Pre-compute indices and vocabularies (shared)
    idx_sw = build_inverted_index(True)
    idx_nosw = build_inverted_index(False)
    vocab_info = build_all_vocab_with_df()
    all_vocab = get_all_vocab_terms()

    # Label dropdown: "baterai  (df=3)" — user langsung tahu punya hasil
    def _vocab_label(t):
        df = vocab_info[t]["df_sw"]
        if df == 0:
            return f"{t}  [df=0 — hanya ada di Versi B]"
        return f"{t}  (df={df})"

    # ══════════════════════════════════════════════════════
    # TAB 1: CONTOH LIBRARY (20+ VERIFIED QUERIES)
    # ══════════════════════════════════════════════════════
    with tab_examples:
        st.write(
            "Jelajahi **24 query terverifikasi** yang dikelompokkan berdasarkan kompleksitas. "
            "Klik tombol untuk langsung menjalankan atau copy ke builder."
        )
        
        st.divider()
        
        # Helper function untuk render query card + results
        def render_query_example_card(query_dict, card_key):
            """Render query card dengan inline result display"""
            with st.container(border=True):
                col_info, col_btn = st.columns([4, 1], gap="small")
                
                with col_info:
                    st.markdown(f"**`{query_dict['query']}`**")
                    st.caption(query_dict['explanation'])
                    with st.expander("Detail", expanded=False):
                        st.write(f"Dokumen: {', '.join(query_dict['expected_docs'])}")
                
                with col_btn:
                    if st.button("Run", key=card_key, help="Jalankan query", use_container_width=True, type="primary"):
                        st.session_state["active_example"] = query_dict["query"]
                        st.rerun()
            
            # Display result if this is active example
            if st.session_state.get("active_example") == query_dict["query"]:
                st.markdown("---")
                query_str = query_dict["query"]
                query_terms = extract_query_terms(query_str)
                res_sw, steps_sw = boolean_query(query_str, idx_sw)
                res_nosw, steps_nosw = boolean_query(query_str, idx_nosw)
                _render_query_results(
                    query_str, query_terms, res_sw, res_nosw, steps_sw, steps_nosw,
                    idx_sw, idx_nosw, vocab_info
                )
                st.markdown("---")
        
        # ── Kategori 1: AND Operator ───────────────────────
        st.markdown("### AND Operator — Irisan (Intersection)")
        st.caption("Cari dokumen yang mengandung **SEMUA** term yang diberikan")
        
        and_queries = [q for q in VERIFIED_QUERIES if 
                      "AND" in q["query"] and 
                      "OR" not in q["query"] and 
                      "NOT" not in q["query"]]
        
        for i, qex in enumerate(and_queries[:6]):
            render_query_example_card(qex, f"and_run_{i}")
        
        st.divider()
        
        # ── Kategori 2: OR Operator ────────────────────────
        st.markdown("### OR Operator — Gabungan (Union)")
        st.caption("Cari dokumen yang mengandung **MINIMAL SATU** dari beberapa term")
        
        or_queries = [q for q in VERIFIED_QUERIES if 
                     "OR" in q["query"] and 
                     "NOT" not in q["query"]]
        
        for i, qex in enumerate(or_queries[:4]):
            render_query_example_card(qex, f"or_run_{i}")
        
        st.divider()
        
        # ── Kategori 3: NOT Operator ──────────────────────
        st.markdown("### NOT Operator — Negasi (Exclusion)")
        st.caption("Cari dokumen dengan term pertama tapi **BUKAN** term kedua")
        
        not_queries = [q for q in VERIFIED_QUERIES if 
                      "NOT" in q["query"] and 
                      "OR" not in q["query"]]
        
        for i, qex in enumerate(not_queries[:4]):
            render_query_example_card(qex, f"not_run_{i}")
        
        st.divider()
        
        # ── Kategori 4: Kompleks (AND+NOT) ────────────────
        st.markdown("### Kombinasi — AND + NOT (Complex)")
        st.caption("Kombinasi operator untuk query lebih spesifik dan detail")
        
        complex_and_not = [q for q in VERIFIED_QUERIES if 
                          "AND" in q["query"] and 
                          "NOT" in q["query"] and 
                          "OR" not in q["query"]]
        
        for i, qex in enumerate(complex_and_not[:4]):
            render_query_example_card(qex, f"complex_run_{i}")
        
        st.divider()
        
        # ── Kategori 5: Advanced (dengan Parenthesis) ──────
        st.markdown("### Advanced — Parenthesis & Operator Kompleks")
        st.caption("Query advanced dengan kontrol presedeni menggunakan tanda kurung `(` `)`")
        
        advanced_queries = [q for q in VERIFIED_QUERIES if 
                           "(" in q["query"]]
        
        for i, qex in enumerate(advanced_queries):
            render_query_example_card(qex, f"adv_run_{i}")

    # ══════════════════════════════════════════════════════
    # TAB 2: CUSTOM QUERY BUILDER
    # ══════════════════════════════════════════════════════
    with tab_builder:
        st.write(
            "Bangun query Boolean custom dengan memilih term dan operator dari dropdown — "
            "tanpa perlu mengetik manual. "
            "Urutan presedensi: **`()`** > **`NOT`** > **`AND`** > **`OR`**."
        )

        # ── Session state ──────────────────────────────────────
        if "bq_tokens" not in st.session_state:
            st.session_state["bq_tokens"] = []

        st.divider()

        # ══════════════════════════════════════════════════════
        # SECTION 1: Query Preview (Top)
        # ══════════════════════════════════════════════════════
        st.markdown("### Query Preview")
        
        tokens = st.session_state["bq_tokens"]
        q_val = " ".join(tokens) if tokens else ""
        
        if tokens:
            # Light theme badge display
            badge_parts = []
            for tok in tokens:
                if tok == "AND":
                    badge_html = badge_operator("AND", "blue")
                    badge_parts.append(badge_html)
                elif tok == "OR":
                    badge_html = badge_operator("OR", "blue")
                    badge_parts.append(badge_html)
                elif tok == "NOT":
                    badge_html = badge_operator("NOT", "blue")
                    badge_parts.append(badge_html)
                elif tok in ("(", ")"):
                    badge_html = badge_operator(tok, "blue")  # Show the actual ( or ) symbol
                    badge_parts.append(badge_html)
                else:
                    df_tok = vocab_info.get(tok, {}).get("df_sw", 0)
                    if df_tok == 0:
                        color = "rgba(239, 68, 68, 0.1)"  # Red light
                        border = "1px solid rgba(239, 68, 68, 0.3)"
                        text_color = "#DC2626"
                    else:
                        color = "rgba(59, 130, 246, 0.1)"  # Blue light
                        border = "1px solid rgba(59, 130, 246, 0.3)"
                        text_color = "#2563EB"
                    
                    badge_html = f'''<span style="
                        background-color: {color};
                        color: {text_color};
                        padding: 6px 12px;
                        border-radius: 6px;
                        font-weight: 500;
                        margin: 2px 3px;
                        display: inline-block;
                        font-family: monospace;
                        font-size: 0.9em;
                        border: {border};
                    ">{tok}</span>'''
                    badge_parts.append(badge_html)

            badges_html = (
                f'<div style="padding:16px;background-color:{COLORS["bg_secondary"]};'
                f'border-radius:10px;border:1px solid {COLORS["border"]};margin:12px 0;'
                f'line-height:2;">'
                + "".join(badge_parts)
                + "</div>"
            )
            st.markdown(badges_html, unsafe_allow_html=True)
            st.code(q_val, language="text")
        else:
            # Empty state with light theme
            empty_html = (
                f'<div style="padding:24px;background-color:{COLORS["bg_secondary"]};'
                f'border-radius:10px;border:2px dashed {COLORS["border"]};'
                f'text-align:center;color:{COLORS["text_secondary"]};">'
                f'<p style="margin:0;font-size:1.1em;font-weight:600;">Start Building Your Query</p>'
                f'<p style="margin:8px 0 0 0;font-size:0.9em;">Select terms and operators below</p>'
                f'</div>'
            )
            st.markdown(empty_html, unsafe_allow_html=True)

        st.divider()

        # ── Quick Action Buttons ───────────────────────────────
        if tokens:
            col_action1, col_action2, col_action3 = st.columns([1.5, 1.5, 1])
            with col_action1:
                if st.button("Run Query", key="bq_run", use_container_width=True, type="primary"):
                    if not tokens:
                        st.warning("Query masih kosong.")
                    else:
                        val_errors = validate_query_tokens(tuple(tokens))
                        if val_errors:
                            st.error("Query tidak valid:")
                            for err in val_errors:
                                st.markdown(f"- {err}")
                        else:
                            query_terms = extract_query_terms(q_val)
                            res_sw, steps_sw = boolean_query(q_val, idx_sw)
                            res_nosw, steps_nosw = boolean_query(q_val, idx_nosw)
                            _render_query_results(q_val, query_terms, res_sw, res_nosw, steps_sw, steps_nosw, 
                                                 idx_sw, idx_nosw, vocab_info)
            with col_action2:
                if st.button("Reset", key="bq_clear", use_container_width=True):
                    st.session_state["bq_tokens"] = []
                    st.rerun()
            with col_action3:
                if st.button("Undo", key="bq_back", use_container_width=True):
                    if st.session_state["bq_tokens"]:
                        st.session_state["bq_tokens"].pop()
                        st.rerun()

        st.divider()

        # ══════════════════════════════════════════════════════
        # SECTION 2: Term Selection
        # ══════════════════════════════════════════════════════
        st.markdown("### Add Term")
        st.caption("Terms are color-coded: A=With Stopword Removal, B=Without Stopword Removal")
        
        col_term, col_info = st.columns([2, 1])
        
        with col_term:
            PLACEHOLDER = "Select a term..."
            
            def term_label_bq(t):
                if t == PLACEHOLDER:
                    return PLACEHOLDER
                df_a = vocab_info[t].get('df_sw', 0)
                df_b = vocab_info[t].get('df_nosw', 0)
                versions = []
                if df_b > 0:
                    versions.append(f"B({df_b})")
                if df_a > 0:
                    versions.append(f"A({df_a})")
                version_str = " ".join(versions) if versions else "[?]"
                return f"{t}  [{version_str}]"
            
            term_choice = st.selectbox(
                "Available terms:",
                options=[PLACEHOLDER] + all_vocab,
                format_func=term_label_bq,
                key="bq_term_pick",
                label_visibility="collapsed",
            )
            
            if term_choice != PLACEHOLDER:
                if st.button("Add Term", key="bq_add_term", use_container_width=True, type="secondary"):
                    st.session_state["bq_tokens"].append(term_choice)
                    st.rerun()
        
        with col_info:
            st.markdown("**Version Status**")
            if term_choice != PLACEHOLDER:
                df_a = vocab_info[term_choice].get('df_sw', 0)
                df_b = vocab_info[term_choice].get('df_nosw', 0)
                if df_b == 0 and df_a == 0:
                    st.error("Not found")
                elif df_b > 0 and df_a > 0:
                    st.success(f"A: {df_a} docs\nB: {df_b} docs")
                elif df_b > 0:
                    st.info(f"Only in B\n({df_b} docs)")
                else:
                    st.warning(f"Only in A\n({df_a} docs)")
            else:
                st.caption("Select a term")

        st.divider()

        # ══════════════════════════════════════════════════════
        # SECTION 3: Operator Selection
        # ══════════════════════════════════════════════════════
        st.markdown("### Add Operator")
        
        op_cols = st.columns(5, gap="small")
        operators = [
            ("AND", "bq_op_and", "Intersection"),
            ("OR", "bq_op_or", "Union"),
            ("NOT", "bq_op_not", "Negation"),
            ("(", "bq_op_lp", "Left Paren"),
            (")", "bq_op_rp", "Right Paren"),
        ]
        
        for col, (lbl, key, desc) in zip(op_cols, operators):
            with col:
                if st.button(lbl, key=key, use_container_width=True, help=desc):
                    st.session_state["bq_tokens"].append(lbl)
                    st.rerun()

        st.divider()

        # ══════════════════════════════════════════════════════
        # SECTION 4: Advanced Editing
        # ══════════════════════════════════════════════════════
        if tokens:
            with st.expander("Advanced Edit", expanded=False):
                st.markdown("**Remove Token**")
                col_del1, col_del2 = st.columns([3, 1])
                
                tok_options = [f"[{i}] {t}" for i, t in enumerate(tokens)]
                with col_del1:
                    tok_to_del = st.selectbox(
                        "Select token:",
                        options=["— none —"] + tok_options,
                        key="bq_del_sel",
                        label_visibility="collapsed",
                    )
                with col_del2:
                    st.write("")
                    if st.button("Delete", key="bq_del_btn", use_container_width=True):
                        if tok_to_del != "— none —":
                            del_idx = int(tok_to_del.split("]")[0].replace("[", ""))
                            st.session_state["bq_tokens"].pop(del_idx)
                            st.rerun()

        st.divider()

        # ══════════════════════════════════════════════════════
        # WARNING: Terms with version issues
        # ══════════════════════════════════════════════════════
        if tokens:
            warnings_list = []
            for t in tokens:
                if t in ("AND", "OR", "NOT", "(", ")"):
                    continue
                df_a = vocab_info.get(t, {}).get("df_sw", 0)
                df_b = vocab_info.get(t, {}).get("df_nosw", 0)
                if df_a == 0 and df_b > 0:
                    warnings_list.append(f"{t} (only in B)")
                elif df_b == 0 and df_a > 0:
                    warnings_list.append(f"{t} (only in A)")
                elif df_a == 0 and df_b == 0:
                    warnings_list.append(f"{t} (not found)")
            
            if warnings_list:
                st.markdown(alert_box(
                    f"Version mismatch: {', '.join(warnings_list)}",
                    "warning"
                ), unsafe_allow_html=True)

        st.divider()

        # ══════════════════════════════════════════════════════
        # Learning: Operator Precedence
        # ══════════════════════════════════════════════════════
        with st.expander("Learn: Operator Precedence", expanded=False):
            prec_cols = st.columns(4)
            with prec_cols[0]:
                st.markdown("**Highest**\n`( )`\nParenthesis")
            with prec_cols[1]:
                st.markdown("**High**\n`NOT`\nNegation")
            with prec_cols[2]:
                st.markdown("**Medium**\n`AND`\nIntersection")
            with prec_cols[3]:
                st.markdown("**Low**\n`OR`\nUnion")
            
            st.caption("Example: `A OR B AND NOT C` is evaluated as `A OR (B AND (NOT C))`")

    # ══════════════════════════════════════════════════════════
    # DETECT RUN FROM EXAMPLES TAB
    # ══════════════════════════════════════════════════════════
    if "run_query" in st.session_state and st.session_state.get("show_result"):
        st.markdown("---")
        st.markdown("## Query Results")
        query_str = st.session_state["run_query"]
        tokens = query_str.split()
        query_terms = extract_query_terms(query_str)
        res_sw, steps_sw = boolean_query(query_str, idx_sw)
        res_nosw, steps_nosw = boolean_query(query_str, idx_nosw)
        _render_query_results(query_str, query_terms, res_sw, res_nosw, steps_sw, steps_nosw, 
                             idx_sw, idx_nosw, vocab_info)
        st.session_state["show_result"] = False


def _render_query_results(q_val, query_terms, res_sw, res_nosw, steps_sw, steps_nosw, 
                         idx_sw, idx_nosw, vocab_info):
    """Helper function untuk render hasil query"""
    st.markdown(f"### Hasil Query: `{q_val}`")
    sum_a, sum_b = st.columns(2)
    sum_a.metric("Version A (With SW removal)", f"{len(res_sw)} docs")
    sum_b.metric("Version B (No SW removal)", f"{len(res_nosw)} docs")

    # ═══════════════════════════════════════════════
    # Helper functions untuk tampilan pedagogis
    # ═══════════════════════════════════════════════
    def vec_str(doc_set):
        return "".join("1" if d in doc_set else "0" for d in DOC_IDS)

    def make_bits(doc_set):
        return {d: (1 if d in doc_set else 0) for d in DOC_IDS}

    def build_pedagogical(steps):
        """
        Ubah langkah parser menjadi baris tabel pembahasan.
        Tiap baris: komponen, keterangan, bits, vec, is_final
        """
        rows = []
        for step in steps:
            stype  = step["type"]
            result = step.get("result", [])
            bits   = make_bits(result)
            vec    = vec_str(result)
            op_lbl = step.get("op_label", stype)

            if stype == "TERM":
                rows.append({
                    "komponen":   step["term"],
                    "keterangan": "",
                    "bits": bits, "vec": vec, "is_final": False,
                })
            elif stype == "NOT":
                orig_vec = vec_str(step["operand"])
                rows.append({
                    "komponen":   f"NOT {step['operand']}",
                    "keterangan": f"Kebalikan dari {orig_vec}",
                    "bits": bits, "vec": vec, "is_final": False,
                })
            elif stype in ("AND", "OR"):
                rows.append({
                    "komponen":   op_lbl,
                    "keterangan": (
                        f"{vec_str(step['operand_left'])} "
                        f"{op_lbl.split()[0]} "
                        f"{vec_str(step['operand_right'])}"
                    ),
                    "bits": bits, "vec": vec, "is_final": False,
                })
        if rows:
            rows[-1]["is_final"] = True
        return rows

    def style_bin_df(df):
        """Warna sel: 1=biru muda, 0=abu muda. Baris terakhir=biru. Teks hitam untuk kontras tinggi."""
        def cell_color(v):
            if v == 1:
                return "background:#DBEAFE;color:#000000;text-align:center;font-weight:bold;font-size:16px;padding:8px"
            if v == 0:
                return "background:#F9FAFB;color:#000000;text-align:center;font-weight:bold;font-size:16px;padding:8px"
            return "text-align:left;padding:8px"
        styled = df.style
        for d in DOC_IDS:
            if d in df.columns:
                styled = styled.map(cell_color, subset=[d])
        def hl_last(row):
            if row.name == len(df) - 1:
                return ["background:#2563EB;color:white;font-weight:bold;font-size:16px;padding:8px"] * len(row)
            return ["text-align:left;padding:8px"] * len(row)
        styled = styled.apply(hl_last, axis=1)
        return styled

    def render_full_solution(col, steps, result_set, index, versi_label):
        with col:
            st.markdown(f"### {versi_label}")

            # ── 1. DIKETAHUI ─────────────────────────────
            st.markdown("#### 1. Diketahui — Term-Document Matrix")
            st.caption(
                "Vektor biner setiap term dalam query. "
                "1 = term ada di dokumen tersebut, 0 = tidak ada."
            )
            diket_rows = []
            for t in query_terms:
                term_set = set(index.get(t, {}).keys())
                row = {"Term (Kata)": t}
                for d in DOC_IDS:
                    row[d] = 1 if d in term_set else 0
                row["Vektor Biner"] = vec_str(term_set)
                diket_rows.append(row)
            df_diket = pd.DataFrame(diket_rows)

            def style_diket(df):
                def cc(v):
                    if v == 1:
                        return "background:#DBEAFE;color:#000000;text-align:center;font-weight:bold;font-size:16px;padding:8px"
                    if v == 0:
                        return "background:#F9FAFB;color:#000000;text-align:center;font-weight:bold;font-size:16px;padding:8px"
                    return "text-align:left;padding:8px"
                s = df.style
                for d in DOC_IDS:
                    if d in df.columns:
                        s = s.map(cc, subset=[d])
                return s

            st.dataframe(style_diket(df_diket), use_container_width=True, hide_index=True)

            # ── 2. DITANYA ───────────────────────────────
            st.markdown("#### 2. Ditanya — Query yang Dievaluasi")
            st.code(q_val, language=None)
            st.caption(
                "Presedensi: () > NOT > AND > OR.  "
                "A NOT B dievaluasi sebagai A AND NOT B (implicit AND)."
            )

            # ── 3. PEMBAHASAN ────────────────────────────
            st.markdown("#### 3. Pembahasan — Langkah Perhitungan")

            if not steps:
                st.info("Tidak ada langkah evaluasi.")
            else:
                ped = build_pedagogical(steps)
                tbl = []
                for pr in ped:
                    row = {
                        "Komponen Logika": pr["komponen"],
                        "Keterangan":      pr["keterangan"],
                    }
                    for d in DOC_IDS:
                        row[d] = pr["bits"][d]
                    row["Vektor Biner"] = pr["vec"]
                    docs_in = sorted(d for d in DOC_IDS if pr["bits"][d] == 1)
                    row["Hasil Dokumen"] = ", ".join(docs_in) if docs_in else "Tidak ada"
                    tbl.append(row)
                df_pem = pd.DataFrame(tbl)
                st.dataframe(style_bin_df(df_pem), use_container_width=True, hide_index=True)
                st.caption(
                    "**Cara membaca tabel:**\n"
                    "- 🟩 **Hijau** (1) = term ada di dokumen  |  ⬜ **Abu** (0) = term tidak ada\n"
                    "- **Vektor Biner** = rangkaian 1 dan 0 untuk doc1-doc5 (misal: `11010`)\n"
                    "- **Hasil Dokumen** = dokumen mana yang punya vektor tersebut\n"
                    "- **Baris BIRU (paling bawah)** = hasil akhir query "
                )

            # ── 4. ANALISIS HASIL ────────────────────────
            st.markdown("#### 4. Analisis Hasil & Kesimpulan")
            final_docs = sorted(result_set)

            if steps:
                ped = build_pedagogical(steps)
                for pr in ped:
                    docs_in = sorted(d for d in DOC_IDS if pr["bits"][d] == 1)
                    docs_str = ", ".join(docs_in) if docs_in else "•••"

                    if pr["is_final"]:
                        # Tampilkan kesimpulan akhir dengan highlight jelas
                        st.info(
                            f"**🎯 KESIMPULAN:**\n\n"
                            f"Vektor Akhir: `{pr['vec']}`\n\n"
                            f"Dokumen yang cocok: **{docs_str if docs_in else 'Tidak ada dokumen'}**"
                        )
                    elif pr["komponen"].startswith("NOT "):
                        st.markdown(
                            f"- **{pr['komponen']}** = `{pr['vec']}` → Dokumen: {docs_str}"
                        )
                    elif pr["komponen"] in ("AND", "OR") or any(
                        op in pr["komponen"] for op in ("AND", "OR")
                    ):
                        st.markdown(
                            f"- **{pr['komponen']}** = `{pr['vec']}` → Dokumen: {docs_str}"
                        )
                    else:
                        st.markdown(
                            f"- **{pr['komponen']}** = `{pr['vec']}` → Dokumen: {docs_str}"
                        )

                if not final_docs:
                    st.warning(
                        f"**Tidak ada dokumen yang cocok**\n\n"
                        f"Vektor akhir = `{'0' * len(DOC_IDS)}` (nol semua)\n\n"
                        f"Artinya: Tidak ada dokumen yang memenuhi SEMUA kriteria query."
                    )

            # ── 5. DETAIL DOKUMEN HASIL ──────────────────
            st.markdown("#### 5. Detail Dokumen yang Cocok")

            if not final_docs:
                st.error("Tidak ada dokumen yang cocok.")
                st.caption(
                    "Sistem case-sensitive. "
                    "Gunakan tab Inverted Index untuk melihat term yang tersedia."
                )
                return

            st.success(f"{len(final_docs)} dari {len(DOC_IDS)} dokumen cocok")

            summary = []
            for doc_id in final_docs:
                tf_total = sum(
                    index.get(t, {}).get(doc_id, {}).get("freq", 0)
                    for t in query_terms
                )
                summary.append({
                    "Dokumen":             doc_id,
                    "Judul":               DOCUMENTS[doc_id]["judul"],
                    "Total TF Term Query": tf_total,
                })
            st.dataframe(
                pd.DataFrame(summary), use_container_width=True, hide_index=True
            )

            for doc_id in final_docs:
                doc = DOCUMENTS[doc_id]
                from helpers import get_domain
                domain = get_domain(doc["url"])
                with st.container(border=True):
                    st.markdown(f"**{doc_id}** — {doc['judul']}")
                    st.caption(f"Sumber: {doc['sumber']}  |  {domain}")

                    entry_rows = []
                    for t in query_terms:
                        if doc_id in index.get(t, {}):
                            p = index[t][doc_id]
                            entry_rows.append({
                                "Term":          t,
                                "TF":            p["freq"],
                                "Posisi (raw)":  str(p["positions"]),
                                "Posting Entry": fmt_posting(
                                    doc_id, p["freq"], p["positions"]
                                ),
                            })
                        else:
                            entry_rows.append({
                                "Term":          t,
                                "TF":            0,
                                "Posisi (raw)":  "-",
                                "Posting Entry": "(tidak ada)",
                            })
                    st.dataframe(
                        pd.DataFrame(entry_rows),
                        use_container_width=True,
                        hide_index=True,
                    )

                    preview = doc["teks"][:600]
                    for t in query_terms:
                        preview = preview.replace(
                            t,
                            f'<mark style="background:#e67700;color:white;'
                            f'padding:1px 5px;border-radius:4px;'
                            f'font-weight:bold">{t}</mark>',
                        )
                    st.markdown(preview + "...", unsafe_allow_html=True)

    col_va, col_vb = st.columns(2)
    render_full_solution(
        col_va, steps_sw,   res_sw,   idx_sw,
        "Versi A — Dengan Stopword Removal",
    )
    render_full_solution(
        col_vb, steps_nosw, res_nosw, idx_nosw,
        "Versi B — Tanpa Stopword Removal",
    )
