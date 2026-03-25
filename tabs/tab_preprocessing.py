# ══════════════════════════════════════════════════════════════
# TAB 2 – PRE-PROCESSING
# ══════════════════════════════════════════════════════════════

import streamlit as st
import pandas as pd
from config import DOCUMENTS
from helpers import tokenize, remove_stopwords, apply_stemming
from indexing import get_document_tokens, get_doc_options_pp


def render_tab_preprocessing():
    """Render Tab 2 - Pre-processing"""
    st.subheader("Pre-processing")
    st.write(
        "Perbandingan hasil pre-processing antar dokumen. "
        "Tidak ada **casefolding** maupun **stemming**. "
        "Tokenisasi menggunakan regex `[A-Za-z0-9]+`."
    )

    # Dropdown dokumen — label bersih tanpa truncation "..."
    DOC_OPTIONS_PP = get_doc_options_pp()
    doc_sel = st.selectbox(
        "Pilih dokumen:",
        options=list(DOC_OPTIONS_PP.keys()),
        format_func=lambda d: DOC_OPTIONS_PP[d],
        key="pp_doc",
    )

    doc = DOCUMENTS[doc_sel]
    raw_tokens, sw_removed_tokens, stemmed_tokens, sw_and_stemmed_tokens = get_document_tokens(doc_sel)
    removed_tokens  = [t for t in raw_tokens if t.lower() in __import__('config').STOPWORDS_ID]
    removed_unique  = sorted(set(removed_tokens))

    st.markdown(f"**Dokumen dipilih:** {doc['judul']}")
    with st.expander("Lihat teks asli dokumen", expanded=False):
        st.write(doc["teks"])

    st.divider()

    # ── STEP 1: Tokenisasi ──
    st.markdown("### Step 1 — Tokenisasi")
    st.info(
        "Teks dipecah menjadi token menggunakan ekspresi reguler. "
        "Tanda baca dan spasi diabaikan. "
        "**Casefolding tidak dilakukan** — `Tesla` ≠ `tesla`."
    )

    s1_left, s1_right = st.columns([1, 3])
    with s1_left:
        st.metric("Total token",  len(raw_tokens))
        st.metric("Token unik",   len(set(raw_tokens)))
    with s1_right:
        token_df = pd.DataFrame([{"Posisi": i, "Token": t} for i, t in enumerate(raw_tokens)])
        st.dataframe(token_df, use_container_width=True, height=280)

    st.divider()

    # ── STEP 2: Stopword Removal (side-by-side) ──
    st.markdown("### Step 2 — Stopword Removal")
    st.write("Perbandingan **Versi A** (stopword dihapus) vs **Versi B** (semua token dipertahankan).")

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown("#### Versi A — Dengan Stopword Removal")
        st.metric(
            "Token tersisa",
            len(sw_removed_tokens),
            delta=f"-{len(raw_tokens) - len(sw_removed_tokens)} dihapus",
        )

        st.markdown("**Token yang dipertahankan:**")
        # Pasangkan setiap token dengan posisi ASLI dari raw_tokens (bukan urutan filter)
        filt_with_pos = [
            (pos, t) for pos, t in enumerate(raw_tokens)
            if t.lower() not in __import__('config').STOPWORDS_ID
        ]
        df_filt = pd.DataFrame([
            {"Posisi Asli": pos, "Token": t}
            for pos, t in filt_with_pos
        ])
        st.dataframe(df_filt, use_container_width=True, height=260)

        st.markdown("**Stopwords yang dihapus dari dokumen ini:**")
        if removed_unique:
            df_sw = pd.DataFrame([
                {"Stopword": t, "Kemunculan": removed_tokens.count(t)}
                for t in removed_unique
            ]).sort_values("Kemunculan", ascending=False).reset_index(drop=True)
            st.dataframe(df_sw, use_container_width=True, height=200)
        else:
            st.info("Tidak ada stopword yang dihapus.")

    with col_b:
        st.markdown("#### Versi B — Tanpa Stopword Removal")
        st.metric("Token tersisa", len(raw_tokens), delta="tidak ada yang dihapus")

        st.markdown("**Semua token dipertahankan:**")
        # Posisi raw = posisi yang sama dengan yang dicatat di inverted index
        df_all = pd.DataFrame([{"Posisi": i, "Token": t} for i, t in enumerate(raw_tokens)])
        st.dataframe(df_all, use_container_width=True, height=260)

        st.warning(
            "Tanpa stopword removal, kata umum seperti `dan`, `di`, `yang`, `tidak` "
            "masuk ke inverted index. "
            "Query dengan kata tersebut akan mengembalikan **semua dokumen** — "
            "mengurangi presisi pencarian."
        )

    st.divider()

    # ── STEP 3: Stemming ──
    st.markdown("### Step 3 — Stemming")
    st.info(
        "Stemming menghilangkan akhiran kata (suffix) untuk mendapat bentuk dasar. "
        "Contoh: `mobil` ← `mobilnya`, `mobilisasi` ← `dimobilisasi`. "
        "Menggunakan rule-based stemmer untuk Bahasa Indonesia."
    )

    stem_col_a, stem_col_b = st.columns(2)

    with stem_col_a:
        st.markdown("#### Versi with Stemming (Raw → Stemmed)")
        st.metric(
            "Token setelah stemming",
            len(stemmed_tokens),
            delta=f"berbeda dari raw (ulang diperlukan)",
        )

        st.markdown("**Token setelah stemming:**")
        stem_with_raw = [
            {"Posisi": i, "Token Asli": raw_tokens[i], "Token Stem": stemmed_tokens[i]}
            for i in range(len(raw_tokens))
        ]
        df_stem = pd.DataFrame(stem_with_raw)
        st.dataframe(df_stem, use_container_width=True, height=260)

    with stem_col_b:
        st.markdown("#### Versi Kombinasi (SW Removal + Stemming)")
        st.metric(
            "Token akhir",
            len(sw_and_stemmed_tokens),
            delta=f"-{len(raw_tokens) - len(sw_and_stemmed_tokens)} total berkurang",
        )

        st.markdown("**Token (Stopword Removal + Stemming):**")
        combined_rows = []
        for i, raw in enumerate(raw_tokens):
            if raw.lower() not in __import__('config').STOPWORDS_ID:
                combined_rows.append({
                    "Posisi": i,
                    "Token Asli": raw,
                    "Setelah SW Removal": raw,
                    "Setelah Stemming": stemmed_tokens[i]
                })
        df_combined = pd.DataFrame(combined_rows)
        st.dataframe(df_combined, use_container_width=True, height=260)

    st.divider()

    # ── Ringkasan semua dokumen ──
    st.markdown("### Ringkasan Pre-processing Semua Dokumen")
    summary_rows = []
    for did, ddoc in DOCUMENTS.items():
        raw  = tokenize(ddoc["teks"])
        filt = remove_stopwords(raw)
        stemmed = apply_stemming(raw)
        stemmed_unique = len(set(stemmed))
        summary_rows.append({
            "ID":                           did,
            "Judul (singkat)":              ddoc["judul"][:50] + "...",
            "Token Mentah":                 len(raw),
            "Token Unik (Raw)":             len(set(raw)),
            "Token Setelah Stemming":       len(stemmed),
            "Token Unik (Stemmed)":         stemmed_unique,
            "Token (SW Removed)":           len(filt),
            "Token Unik (SW)":              len(set(filt)),
            "Pengurangan SW (%)":           f"{(len(raw)-len(filt))/len(raw)*100:.1f}%",
        })
    st.dataframe(
        pd.DataFrame(summary_rows),
        use_container_width=True,
        hide_index=True,
    )
