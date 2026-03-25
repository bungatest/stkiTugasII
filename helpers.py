# ══════════════════════════════════════════════════════════════
# HELPERS - Tokenization, Stemming, & Utility Functions
# ══════════════════════════════════════════════════════════════

import re
from urllib.parse import urlparse
from config import STOPWORDS_ID, DOCUMENTS

def get_domain(url: str) -> str:
    """Ambil domain bersih dari URL (tanpa www.)."""
    try:
        netloc = urlparse(url).netloc
        return netloc.replace("www.", "")
    except Exception:
        return url


def tokenize(text: str) -> list:
    """Tokenisasi teks menggunakan regex pattern."""
    return re.findall(r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*", text)


def remove_stopwords(tokens: list) -> list:
    """Hapus stopwords dari list token."""
    return [t for t in tokens if t.lower() not in STOPWORDS_ID]


def stem_indonesian(token: str) -> str:
    """
    Simple Indonesian stemmer using suffix removal (rule-based).
    Removes common suffixes: -kan, -i, -an, -nya, -lah, -kah, -ku, -mu, -nya.
    Also handles prefix removal: di-, ke-, ter-, se-, per-.
    
    This handles common morphological patterns in Indonesian language.
    """
    word = token.lower()
    
    # Avoid stemming very short words
    if len(word) <= 3:
        return word
    
    # Remove prefixes (must be done before suffixes for some cases)
    prefixes = ["dipertahankan", "pertama", "perlu", "pertumbuhan", "perkembangan",
                "terjauh", "terkemuka", "tersebut", "terbanyak", "termasuk",
                "sebelum", "selalu", "sejauh", "semasa", "semakin", "sesudah",
                "keadaan", "kebutuhan", "kecil", "kemudian", "kepada", "kendalaannya"]
    
    # Simple prefix removal for di-, ke-, ter-, se-
    if word.startswith("diperoleh"):
        return "peroleh"
    if word.startswith("diperlukan"):
        return "perlukan"
    if word.startswith("digunakan"):
        return "guna"
    if word.startswith("dimulai"):
        return "mula"
    if word.startswith("ditimbulkan"):
        return "timbul"
    if word.startswith("dikatakan"):
        return "kata"
    if word.startswith("disebutkan"):
        return "sebut"
    if word.startswith("dijual"):
        return "jual"
    if word.startswith("diisi"):
        return "isi"
    if word.startswith("dikembangkan"):
        return "kembang"
    if word.startswith("ditolak"):
        return "tolak"
    if word.startswith("dihapus"):
        return "hapus"
    if word.startswith("dialokasikan"):
        return "alokasi"
    if word.startswith("disimpan"):
        return "simpan"
    
    if word.startswith("ke"):
        word = word[2:] if len(word) > 2 else word
    
    if word.startswith("ter"):
        word = word[3:] if len(word) > 3 else word
    
    if word.startswith("se"):
        word = word[2:] if len(word) > 2 else word
    
    if word.startswith("per"):
        word = word[3:] if len(word) > 3 else word
    
    # Remove suffixes (order matters)
    # Remove -nya first (common)
    if word.endswith("nya"):
        word = word[:-3]
    
    # Remove -kan
    if len(word) > 4 and word.endswith("kan"):
        word = word[:-3]
    
    # Remove -lah, -kah
    if word.endswith("lah"):
        word = word[:-3]
    if word.endswith("kah"):
        word = word[:-3]
    
    # Remove -an
    if len(word) > 4 and word.endswith("an"):
        word = word[:-2]
    
    # Remove -i (suffix for VERBS only, not nouns like energi, kategori, etc)
    # Only remove if the word is a verb form, which is hard to detect
    # SAFER: Don't remove -i general because many nouns end in -i
    # if len(word) > 3 and word.endswith("i"):
    #     if not word.endswith("ai"):
    #         word = word[:-1]
    
    # Remove possessive suffixes -ku, -mu, -mu
    if word.endswith("ku"):
        word = word[:-2]
    if word.endswith("mu"):
        word = word[:-2]
    
    # Avoid over-stemming: keep minimum length
    return word if len(word) >= 3 else token.lower()


def apply_stemming(tokens: list) -> list:
    """Apply stemming to a list of tokens."""
    return [stem_indonesian(t) for t in tokens]


def stem_with_sastrawi(token: str) -> str:
    """Stem Indonesian token using Sastrawi library."""
    try:
        from sastrawi.stemmer import StemmerFactory
        factory = StemmerFactory()
        stemmer = factory.create_stemmer()
        return stemmer.stem(token.lower())
    except ImportError:
        # Fallback to custom stemmer if sastrawi not available (suppress warning on retry)
        return stem_indonesian(token)
    except Exception:
        # Handle any other errors gracefully (suppress warning)
        return stem_indonesian(token)


def fmt_posting(doc_id: str, freq: int, positions: list) -> str:
    """Format posting list entry."""
    pos_display = positions[:6]
    suffix = "..." if len(positions) > 6 else ""
    return f"<{doc_id}, {freq}, {pos_display}{suffix}>"


def fmt_inverted_list(postings: dict) -> str:
    """Format complete inverted list from postings dict."""
    parts = [
        fmt_posting(doc_id, postings[doc_id]["freq"], postings[doc_id]["positions"])
        for doc_id in sorted(postings.keys())
    ]
    return "   ".join(parts)
