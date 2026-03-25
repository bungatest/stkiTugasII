# ══════════════════════════════════════════════════════════════
# QUERY - Boolean Query Parsing & Evaluation
# ══════════════════════════════════════════════════════════════

import re
import streamlit as st
from config import DOC_IDS


def tokenize_query(query: str) -> list:
    """Pisahkan query menjadi token: AND/OR/NOT, tanda kurung, dan term."""
    return re.findall(r'\(|\)|AND|OR|NOT|[A-Za-z0-9](?:[A-Za-z0-9_\-]*[A-Za-z0-9])?|[A-Za-z0-9]', query)


def extract_query_terms(query: str) -> list:
    """Ekstrak semua term (bukan operator/kurung) dari query, tanpa duplikat, urutan muncul."""
    seen, terms = set(), []
    for t in tokenize_query(query):
        if t not in ("AND", "OR", "NOT", "(", ")") and t not in seen:
            seen.add(t)
            terms.append(t)
    return terms


class _BoolParser:
    """
    Recursive-descent parser dengan presedensi:
        () > NOT > AND > OR
    Setiap evaluasi merekam satu 'step' ke self.steps.
    """
    def __init__(self, tokens: list, index: dict, all_docs: set):
        self.tokens   = tokens
        self.pos      = 0
        self.index    = index
        self.all_docs = all_docs
        self.steps: list = []

    # ── token helpers ──────────────────────────────────────────
    def _peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def _consume(self):
        tok = self.tokens[self.pos]; self.pos += 1; return tok

    # ── grammar ────────────────────────────────────────────────
    def parse(self) -> set:
        result = self._parse_or()
        return result if result is not None else set()

    def _parse_or(self) -> set:
        left = self._parse_and()
        while self._peek() == "OR":
            self._consume()
            right  = self._parse_and()
            result = (left if left is not None else set()) | \
                     (right if right is not None else set())
            self.steps.append({
                "type":          "OR",
                "op_label":      "OR",
                "operand_left":  sorted(left  if left  is not None else set()),
                "operand_right": sorted(right if right is not None else set()),
                "result":        sorted(result),
            })
            left = result
        return left

    def _parse_and(self) -> set:
        left = self._parse_not()
        # Loop untuk AND eksplisit MAUPUN implicit AND sebelum NOT
        # Standar IR: "A NOT B" identik dengan "A AND NOT B"
        while self._peek() in ("AND", "NOT"):
            explicit_and = self._peek() == "AND"
            if explicit_and:
                self._consume()          # konsumsi token AND
            # Jika NOT: jangan consume di sini, biarkan _parse_not yang handle
            right  = self._parse_not()
            result = (left if left is not None else set()) & \
                     (right if right is not None else set())
            op_label = "AND" if explicit_and else "AND (implisit sebelum NOT)"
            self.steps.append({
                "type":          "AND",
                "op_label":      op_label,
                "operand_left":  sorted(left  if left  is not None else set()),
                "operand_right": sorted(right if right is not None else set()),
                "result":        sorted(result),
            })
            left = result
        return left

    def _parse_not(self) -> set:
        if self._peek() == "NOT":
            self._consume()
            operand = self._parse_not()
            op_set  = operand if operand is not None else set()
            result  = self.all_docs - op_set
            self.steps.append({
                "type":    "NOT",
                "op_label": "NOT",
                "operand": sorted(op_set),
                "result":  sorted(result),
            })
            return result
        return self._parse_atom()

    def _parse_atom(self) -> set:
        if self._peek() == "(":
            self._consume()          # konsumsi '('
            result = self._parse_or()
            if self._peek() == ")":
                self._consume()      # konsumsi ')'
            return result
        tok      = self._consume()
        postings = set(self.index.get(tok, {}).keys())
        self.steps.append({
            "type":     "TERM",
            "term":     tok,
            "postings": sorted(postings),
            "result":   sorted(postings),
        })
        return postings


def boolean_query(query: str, index: dict):
    """Evaluasi query Boolean dengan presedensi () > NOT > AND > OR."""
    all_docs = set(DOC_IDS)
    tokens   = tokenize_query(query)
    parser   = _BoolParser(tokens, index, all_docs)
    result   = parser.parse()
    return result, parser.steps


@st.cache_data
def validate_query_tokens(tokens: tuple) -> tuple:
    """
    Validasi urutan token query sebelum dieksekusi.
    Kembalikan tuple errors (tuple kosong = valid).

    Aturan (IR standard):
    - Token pertama harus TERM, NOT, atau (
    - Setelah TERM / ) : boleh AND, OR, NOT (implicit AND), ), atau end
    - Setelah AND / OR  : harus TERM, NOT, atau (
    - Setelah NOT       : harus TERM atau (
    - Setelah (         : harus TERM, NOT, atau (
    - Kurung harus seimbang
    """
    OPERATORS = {"AND", "OR", "NOT"}
    errors = []

    if not tokens:
        return ("Query kosong.",)

    depth = 0  # kedalaman kurung
    prev  = None

    for i, tok in enumerate(tokens):
        if tok == "(":
            depth += 1
            if prev in ("TERM", ")"):
                errors.append(
                    f"Token [{i}] '(' tidak valid setelah '{prev}' — "
                    "gunakan AND/OR di antara term/kurung dengan kurung buka yang baru. "
                    f"Contoh: 'china AND (bmw OR limbah)' bukan 'china (bmw OR limbah)'."
                )
            prev = "("
        elif tok == ")":
            depth -= 1
            if depth < 0:
                errors.append(f"Token [{i}] ')' tidak memiliki pasangan '(' yang cocok.")
                depth = 0
            if prev in ("AND", "OR", "NOT", "("):
                errors.append(
                    f"Token [{i}] ')' tidak valid setelah '{prev}'."
                )
            prev = ")"
        elif tok == "NOT":
            if prev == "NOT":
                errors.append(f"Token [{i}] 'NOT NOT' berturutan — NOT hanya bisa satu kali per operan.")
            prev = "NOT"
        elif tok in ("AND", "OR"):
            if prev in (None, "AND", "OR", "("):
                errors.append(
                    f"Token [{i}] '{tok}' tidak valid di posisi ini "
                    f"(setelah '{prev}' / di awal query)."
                )
            prev = tok
        else:
            # term biasa
            if prev == ")":
                errors.append(
                    f"Token [{i}] '{tok}' (term) langsung setelah ')' — "
                    "gunakan AND/OR di antaranya."
                )
            prev = "TERM"

    # Cek token terakhir
    if prev in ("AND", "OR", "NOT"):
        errors.append(f"Query berakhir dengan operator '{tokens[-1]}' tanpa term setelahnya.")

    if depth != 0:
        errors.append(f"Terdapat {depth} kurung '(' yang tidak ditutup dengan ')'.")

    return tuple(errors)
