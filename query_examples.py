# ══════════════════════════════════════════════════════════════
# QUERY EXAMPLES - 10 Verified Boolean Queries (SIMPLE & CLEAR)
# ══════════════════════════════════════════════════════════════

"""
PENTING: Semua query di bawah HANYA menggunakan term yang BENAR-BENAR ADA di indexed documents.

DOKUMEN REFERENCE:
  doc1 = Mongabay: Dampak Lingkungan EV
         Terms: baterai, tesla, emis, polus, lingkung, pemerintah, nikel, kobalt, 2030
  
  doc2 = Builder.id: Teknologi Baterai
         Terms: baterai, tesla, lithium, nikel, teknolog, emis, polus
  
  doc3 = Kompas: Ekspor Nikel
         Terms: tesla, nikel, baterai, infrastruk, indonesia, pemerintah, emis
  
  doc4 = PLN: SPKLU & Infrastruktur
         Terms: infrastruk, pln, spklu, polus, indonesia
  
  doc5 = ESDM: Target 2030
         Terms: pemerintah, target, 2030, indonesia, polus, lingkung, emis

STRATEGI: Gunakan term-term di atas untuk membuat 10 query yang jelas dan educational.
"""

VERIFIED_QUERIES = [
    # ═══════════════════════════════════════════════════════════
    # QUERY 1: Single Term (Paling Simple)
    # ═══════════════════════════════════════════════════════════
    {
        "query": "baterai",
        "description": "🟢 Cari dokumen yang membahas BATERAI",
        "expected_docs": ["doc1", "doc2", "doc3"],
        "explanation": "Hanya lookup satu term di index → return doc yang punya term tersebut",
        "level": "Beginner",
    },

    # ═══════════════════════════════════════════════════════════
    # QUERY 2: OR Operator (Gabungan)
    # ═══════════════════════════════════════════════════════════
    {
        "query": "baterai OR infrastruktur",
        "description": "🟢 Cari BATERAI atau INFRASTRUKTUR (atau keduanya)",
        "expected_docs": ["doc1", "doc2", "doc3", "doc4", "doc5"],
        "explanation": "OR = union (gabung semua). Semua doc ada salah satu atau keduanya",
        "level": "Beginner",
    },

    # ═══════════════════════════════════════════════════════════
    # QUERY 3: AND Operator (Irisan)
    # ═══════════════════════════════════════════════════════════
    {
        "query": "baterai AND tesla",
        "description": "🟢 Cari BATERAI DAN TESLA (keduanya harus ada)",
        "expected_docs": ["doc1", "doc2", "doc3"],
        "explanation": "AND = irisan (ambil yang punya keduanya). Ketiga doc punya dua-duanya",
        "level": "Beginner",
    },

    # ═══════════════════════════════════════════════════════════
    # QUERY 4: NOT Operator (Negasi)
    # ═══════════════════════════════════════════════════════════
    {
        "query": "baterai NOT tesla",
        "description": "🟡 Cari BATERAI TAPI TANPA TESLA",
        "expected_docs": [],
        "explanation": "NOT = pengecualian. Tidak ada doc punya baterai tapi tanpa tesla",
        "level": "Intermediate",
    },

    # ═══════════════════════════════════════════════════════════
    # QUERY 5: Multiple OR
    # ═══════════════════════════════════════════════════════════
    {
        "query": "pln OR spklu",
        "description": "🟢 Cari tentang PLN atau SPKLU",
        "expected_docs": ["doc4", "doc5"],
        "explanation": "Hanya doc4 dan doc5 bahas PLN/SPKLU (infrastruktur pengisian)",
        "level": "Beginner",
    },

    # ═══════════════════════════════════════════════════════════
    # QUERY 6: Multiple AND
    # ═══════════════════════════════════════════════════════════
    {
        "query": "infrastruktur AND indonesia",
        "description": "🟡 Cari INFRASTRUKTUR DAN INDONESIA (keduanya)",
        "expected_docs": ["doc3", "doc4", "doc5"],
        "explanation": "AND = semua syarat harus terpenuhi. 3 doc punya keduanya",
        "level": "Intermediate",
    },

    # ═══════════════════════════════════════════════════════════
    # QUERY 7: OR dengan banyak operand
    # ═══════════════════════════════════════════════════════════
    {
        "query": "emisi OR polusi",
        "description": "🟡 Cari EMISI atau POLUSI (dampak lingkungan)",
        "expected_docs": ["doc1", "doc2", "doc3", "doc5"],
        "explanation": "Union: doc1,2,3,5 (punya emisi atau polusi). Doc4 tidak punya keduanya",
        "level": "Intermediate",
    },

    # ═══════════════════════════════════════════════════════════
    # QUERY 8: Triple AND (Ketat)
    # ═══════════════════════════════════════════════════════════
    {
        "query": "pemerintah AND target AND 2030",
        "description": "🟡 Cari PEMERINTAH dan TARGET dan TAHUN 2030",
        "expected_docs": ["doc5"],
        "explanation": "AND bersarang: harus punya KETIGA term. Hanya doc5 semua ada",
        "level": "Intermediate",
    },

    # ═══════════════════════════════════════════════════════════
    # QUERY 9: Parenthesis dengan NOT
    # ═══════════════════════════════════════════════════════════
    {
        "query": "(emisi OR polusi) AND NOT tesla",
        "description": "🔴 Cari (EMISI atau POLUSI) TAPI TIDAK TESLA",
        "explanation": "Step 1: (emisi OR polusi) → {1,2,3,5}. Step 2: NOT tesla → hapus docs dengan tesla. Hasil: {5}",
        "expected_docs": ["doc5"],
        "level": "Advanced",
    },

    # ═══════════════════════════════════════════════════════════
    # QUERY 10: Complex with nested grouping
    # ═══════════════════════════════════════════════════════════
    {
        "query": "tesla AND (nikel OR lithium)",
        "description": "🔴 Cari TESLA dengan NIKEL atau LITHIUM",
        "explanation": "Step 1: (nikel OR lithium) → {1,2,3}. Step 2: tesla → {1,2,3}. AND = {1,2,3}",
        "expected_docs": ["doc1", "doc2", "doc3"],
        "level": "Advanced",
    },
]

# ════════════════════════════════════════════════════════════════
# Featured Queries FOR Showcase (organized by difficulty level)
# ════════════════════════════════════════════════════════════════
FEATURED_QUERIES = [
    {
        "title": "🟢 Beginner - Single & Double Term",
        "description": "Query paling sederhana untuk pemula belajar Boolean",
        "queries": [VERIFIED_QUERIES[0], VERIFIED_QUERIES[1], VERIFIED_QUERIES[2], VERIFIED_QUERIES[4]],
    },
    {
        "title": "🟡 Intermediate - Multiple AND/NOT/OR",
        "description": "Kombinasi operator yang lebih kompleks",
        "queries": [VERIFIED_QUERIES[3], VERIFIED_QUERIES[5], VERIFIED_QUERIES[6], VERIFIED_QUERIES[7]],
    },
    {
        "title": "🔴 Advanced - Parenthesis & Complex",
        "description": "Operator berlapis dengan grouping dan negasi",
        "queries": [VERIFIED_QUERIES[8], VERIFIED_QUERIES[9]],
    },
]


def get_query_by_string(query_string: str):
    """Cari query example berdasarkan query string"""
    for q in VERIFIED_QUERIES:
        if q["query"].lower() == query_string.lower():
            return q
    return None


def get_all_queries():
    """Return semua queries"""
    return VERIFIED_QUERIES


def get_featured_categories():
    """Return queries grouped by category"""
    return FEATURED_QUERIES
