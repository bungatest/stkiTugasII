import streamlit as st
import re
import pandas as pd
from urllib.parse import urlparse
from collections import defaultdict

# ══════════════════════════════════════════════════════════════
# STOPWORDS BAHASA INDONESIA
# ══════════════════════════════════════════════════════════════
STOPWORDS_ID = {
    "ada","adalah","adanya","adapun","agak","agaknya","agar","akan","akankah",
    "akhir","akhiri","akhirnya","aku","akulah","amat","amatlah","anda","andalah",
    "antar","antara","antaranya","apa","apaan","apabila","apakah","apalagi",
    "apatah","artinya","asal","asalkan","atas","atau","ataukah","ataupun",
    "awal","awalnya","bagai","bagaikan","bagaimana","bagaimanakah","bagaimanapun",
    "bagi","bagian","bahkan","bahwa","bahwasanya","baik","bakal","bakalan",
    "balik","banyak","bapak","baru","bawah","beberapa","begini","begitu",
    "belum","belumlah","benar","benarkah","benarlah","berakhir","beri","berikan",
    "berikut","berikutnya","bersama","bertanya","berupa","besar","betul","biasa",
    "biasanya","bila","bilakah","bisa","bisakah","boleh","bolehkah","bolehlah",
    "buat","bukan","bukankah","bukanlah","bukannya","cara","caranya","cukup",
    "dah","dalam","dan","dapat","dari","daripada","datang","dekat","demi",
    "demikian","demikianlah","dengan","depan","di","dia","dialah","diantara",
    "diberi","diberikan","dibuat","didapat","digunakan","dikatakan","dilakukan",
    "dilihat","dimaksud","dimulai","dini","diri","dirinya","disampaikan",
    "disebut","disebutkan","disini","dong","dua","dulu","engkau","entah",
    "guna","gunakan","hal","hampir","hanya","hanyalah","hari","harus",
    "haruslah","harusnya","hendak","hendaklah","hendaknya","hingga","ia",
    "ialah","ibarat","ibaratkan","ibu","ikut","ini","inilah","itu","itulah",
    "jadi","jadilah","jadinya","jangan","jangankan","janganlah","jauh",
    "jawab","jawaban","jelas","jelasnya","jika","jikalau","juga","jumlah",
    "jumlahnya","justro","kali","kalian","kalau","kalaulah","kalaupun",
    "kami","kamilah","kamu","kamulah","kan","kapan","kapankah","karena",
    "karenanya","kata","katakan","katakanlah","katanya","ke","keadaan",
    "kecil","kedua","keduanya","kembali","kemudian","kenapa","kepada",
    "kepadanya","ketika","khususnya","kini","kinilah","kiranya","kita",
    "kitalah","kok","kurang","lagi","lagian","lah","lain","lainnya","lalu",
    "lama","lamanya","langsung","lebih","lewat","lima","luar","macam",
    "maka","makanya","makin","malah","malahan","mampu","mana","manakala",
    "masing","masing-masing","masih","masihlah","mau","maupun","melainkan",
    "melalui","melihat","memang","membuat","memerlukan","meminta","mempunyai",
    "memulai","memungkinkan","mengapa","mengatakan","mengenai","mengerjakan",
    "mengetahui","menggunakan","menjawab","menjelaskan","merupakan","mereka",
    "merekalah","meski","meskipun","misalkan","misalnya","mulai","mungkin",
    "mungkinkah","nah","namun","nanti","nantinya","nyatanya","oleh","olehnya",
    "pada","padanya","padahal","paling","pasti","pastilah","pernah","perlu",
    "perlukah","pertama","pertama-tama","pihak","pihaknya","pula","pun",
    "punya","rasa","rasanya","rata","rupanya","saat","saatnya","saja",
    "sajalah","saling","sama","sama-sama","sampai","sangat","sangatlah",
    "satu","saya","sayalah","se","sebab","sebabnya","sebelum","sebelumnya",
    "sebenarnya","seberapa","sebesar","sebetulnya","sebuah","secara",
    "sedang","sedangkan","sedikit","sedikitnya","segala","segalanya","segera",
    "seharusnya","sehingga","sejak","sejauh","sejenak","sejumlah","sekali",
    "sekaligus","sekarang","seketika","sekiranya","sekitar","sekitarnya",
    "selain","selaku","selalu","selama","selamanya","selanjutnya","seluruh",
    "seluruhnya","semakin","semua","semuanya","semula","sendiri","sendirinya",
    "seolah","seolah-olah","seorang","sepanjang","seperti","sepertinya",
    "serta","sesuatu","sesuatunya","sesudah","sesudahnya","setelah","setempat",
    "setengah","seterusnya","setiap","setidaknya","siapa","siapakah","siapapun",
    "sini","sinilah","soal","soalnya","sudah","sudahlah","supaya","tadi",
    "tadinya","tapi","terus","terutama","tetap","tetapi","tiap","tidak",
    "tidakkah","tidaklah","tiga","tinggal","toh","turut","untuk","usah",
    "usai","wah","wahai","waktu","waktunya","walaupun","ya","yah","yang",
}

# ══════════════════════════════════════════════════════════════
# DOKUMEN
# ══════════════════════════════════════════════════════════════
DOCUMENTS = {
    "doc1": {
        "judul": "Mobil Listrik Transportasi Masa Depan, Apakah Ada Dampak Bagi Lingkungan?",
        "sumber": "Mongabay Indonesia",
        "url": "https://www.mongabay.co.id",
        "teks": (
            "Mobil listrik digadang-gadang sebagai mobil masa depan. Penggunaan mobil listrik diharapkan "
            "dapat ikut mengurangi emisi karbon dari sektor transportasi. Ia dianggap mendukung kontribusi "
            "bagi peningkatan gas rumah kaca di atmosfir. Sejumlah negara telah berkomitmen untuk secara "
            "bertahap menghapus penggunaan kendaraan konvensional berbahan bakar fosil. Salah satu contohnya "
            "yaitu Norwegia yang memastikan mulai tahun 2025 hanya mobil listrik yang dijual di pasaran. "
            "Pemerintah Norwegia terus membangun stasiun pengisian daya gratis untuk mobil listrik. "
            "Pemerintah Eslandia melarang penjualan mobil berbahan bakar fosil mulai tahun 2030. "
            "Tesla santer dikabarkan membangun pabrik di Batang Jawa Tengah. Masuknya Tesla ke Indonesia "
            "disebut sebagai bagian dari upaya membentuk ekosistem pengembangan mobil listrik berbasis "
            "baterai di Indonesia. Penggunaan mobil listrik mengurangi polusi udara di jalanan. "
            "Dibutuhkan sumber listrik ramah lingkungan dari panel surya turbin bayu maupun nuklir. "
            "Baterai mobil listrik terbuat dari elemen logam tanah jarang seperti litium nikel kobalt grafit. "
            "Pembuatan baterai mobil listrik membutuhkan proses penambangan yang menimbulkan pencemaran "
            "dan kerusakan lingkungan. Mobil listrik belum tentu sepenuhnya ramah lingkungan. "
            "Mungkin saja mobil listrik menghasilkan lebih banyak emisi karbon ketimbang mobil konvensional. "
            "Baterai mobil listrik yang sudah tidak terpakai masuk kategori sampah elektronik. "
            "Perlu regulasi agar limbah baterai dari mobil listrik tidak menjadi masalah baru nantinya."
        ),
    },
    "doc2": {
        "judul": "Perkembangan Teknologi Baterai Mobil Listrik 2024",
        "sumber": "Builder.id",
        "url": "https://www.builder.id",
        "teks": (
            "Perkembangan teknologi baterai mobil listrik mengalami kemajuan signifikan beberapa tahun terakhir. "
            "Meningkatnya kesadaran akan pentingnya penggunaan energi terbarukan dan ramah lingkungan mendorong "
            "inovasi baterai. Baterai mobil listrik mengurangi emisi gas rumah kaca dan polusi udara dari "
            "kendaraan bermotor. Perkembangan terbaru adalah penggunaan baterai lithium-ion yang lebih ringan "
            "tahan lama dan kapasitas lebih besar dibandingkan baterai konvensional. Teknologi pengisian cepat "
            "memungkinkan baterai mobil listrik diisi ulang lebih singkat. Infrastruktur pengisian baterai "
            "semakin banyak tersedia di berbagai tempat. Baterai lithium-ion menggunakan lithium sebagai "
            "elektrolitnya dengan kapasitas besar sehingga bisa menyimpan lebih banyak energi. Baterai "
            "solid-state menggunakan elektrolit padat lebih aman dan tahan suhu ekstrem. Teknologi wireless "
            "charging memungkinkan mobil listrik diisi ulang secara nirkabel tanpa kabel pengisian. "
            "Baterai lithium-sulfur memiliki kapasitas energi lebih tinggi dan lebih ringan dari lithium-ion. "
            "Infrastruktur pengisian masih terbatas dan belum merata di seluruh dunia. Negara seperti Jepang "
            "Amerika Serikat dan China membangun jaringan stasiun pengisian luas mendukung mobil listrik. "
            "Produsen Tesla Nissan dan BMW memproduksi mobil listrik. Baterai mobil listrik semakin efisien "
            "mampu menempuh jarak lebih jauh dengan sekali pengisian. Perkembangan baterai mendukung "
            "pengurangan emisi gas rumah kaca dan keberlanjutan lingkungan."
        ),
    },
    "doc3": {
        "judul": "Indonesia Ekspor Bahan Baku Baterai Mobil Listrik ke Tesla",
        "sumber": "Kompas Otomotif",
        "url": "https://otomotif.kompas.com",
        "teks": (
            "Indonesia berencana mengekspor bahan baku berbasis nikel untuk membuat baterai kendaraan listrik "
            "ke Amerika Serikat. Indonesia menyediakan material precursor baterai EV kepada produsen mobil "
            "listrik Tesla. Menteri Energi Bahlil Lahadalia mengatakan Indonesia mengekspor precursor ke AS "
            "untuk Tesla dari Weda Bay. Indonesia sebelumnya mengekspor bahan serupa ke China. Langkah ini "
            "bagian dari upaya Indonesia mengembangkan industri kendaraan listriknya. Indonesia aktif menggoda "
            "Tesla berinvestasi dalam pembuatan baterai dan manufaktur mobil memanfaatkan cadangan nikel yang "
            "kaya. Nikel diolah untuk digunakan dalam baterai EV. Tesla belum memberikan tanggapan mengenai "
            "rencana ekspor tersebut. Langkah ini menunjukkan komitmen Indonesia menjadi pemain utama industri "
            "EV global memanfaatkan sumber daya alam melimpah mendukung transisi mobilitas berkelanjutan. "
            "Indonesia memiliki potensi besar pengembangan industri EV. Tantangan infrastruktur yang masih "
            "perlu diperbaiki dan persaingan negara lain tetap ada. Dengan dukungan kebijakan pemerintah "
            "dan investasi asing dari perusahaan terkemuka seperti Tesla Indonesia berpeluang menjadi "
            "pemimpin industri EV global."
        ),
    },
    "doc4": {
        "judul": "PLN Sukses Tambah Jumlah SPKLU hingga 299% di Seluruh Indonesia Sepanjang 2024",
        "sumber": "PLN Persero",
        "url": "https://web.pln.co.id",
        "teks": (
            "PT PLN Persero mengakselerasi pembangunan infrastruktur kendaraan listrik memberikan kenyamanan "
            "bagi pengguna electric vehicle EV di seluruh Indonesia. Sepanjang 2024 PLN meningkatkan jumlah "
            "Stasiun Pengisian Kendaraan Listrik Umum SPKLU hingga 299% dari 1081 unit menjadi 3233 unit. "
            "Jumlah fasilitas Home Charging Services HCS melonjak 302% dari 9393 menjadi 28356 unit. PLN "
            "meningkatkan jumlah Stasiun Pengisian Listrik Umum SPLU menjadi 9956 unit di 2024. Direktur "
            "Utama PLN Darmawan Prasodjo mengatakan PLN berkomitmen mengembangkan ekosistem kendaraan listrik "
            "kokoh di Indonesia melalui pembangunan infrastruktur pendukung EV secara masif. Langkah ini "
            "bagian dari upaya pengurangan emisi karbon menuju Net Zero Emission NZE tahun 2060. Jumlah "
            "transaksi SPKLU melonjak 337% menjadi 402509 transaksi. Konsumsi listrik EV meningkat 370% dari "
            "2.4 juta kWh menjadi 9.1 juta kWh di 2024. Peningkatan SPKLU signifikan terjadi di jalur Trans "
            "Jawa dan Trans Sumatra. PLN menyediakan 500 unit SPKLU di 297 lokasi sepanjang Trans Jawa dan "
            "Trans Sumatra. PLN Mobile memberikan informasi lokasi SPKLU jarak tempuh dan kebutuhan pengisian "
            "daya sehingga pengguna EV nyaman bepergian tanpa khawatir kehabisan daya kendaraan listrik."
        ),
    },
    "doc5": {
        "judul": "Ini Target Pemerintah untuk Populasi Kendaraan Listrik di Tahun 2030",
        "sumber": "Kementerian ESDM",
        "url": "https://www.esdm.go.id",
        "teks": (
            "Pemerintah Indonesia menargetkan 2 juta unit mobil listrik dan 13 juta unit kendaraan listrik "
            "roda dua di jalan pada tahun 2030. Kementerian ESDM mempercepat pembangunan infrastruktur "
            "pendukung terbentuknya ekosistem kendaraan listrik. Target ambisius penerapan kendaraan listrik "
            "mencakup 2 juta mobil listrik dan 13 juta kendaraan listrik roda dua tahun 2030. Masih terdapat "
            "kesenjangan harga antara kendaraan listrik dan kendaraan konvensional. Pemerintah Indonesia "
            "memberikan insentif pajak dan subsidi untuk mobil listrik mobil hibrida dan sepeda motor listrik. "
            "Indonesia menyiapkan dana USD455 juta mensubsidi penjualan 800 ribu sepeda motor listrik baru "
            "dan konversi 200 ribu sepeda motor bermesin pembakaran. Pemerintah memperbanyak pembangunan "
            "stasiun pengisian kendaraan listrik SPKLU yang pada 2030 membutuhkan 32000 unit SPKLU. PT PLN "
            "menawarkan insentif harga khusus peningkatan sistem kelistrikan dan potongan tarif pengisian "
            "daya semalaman. Pemerintah mengembangkan standar penghematan bahan bakar kendaraan berat untuk "
            "menurunkan emisi jangka pendek dan menengah. Pemerintah mengalokasikan 11.8 juta ton biodiesel "
            "campuran 35% minyak sawit sebagai B35 mengurangi emisi GRK 34.9 juta ton CO2. Kombinasi "
            "regulasi informasi dan insentif mendorong efisiensi energi mitigasi sektor transportasi."
        ),
    },
}

DOC_IDS = list(DOCUMENTS.keys())


# ══════════════════════════════════════════════════════════════
# HELPERS
# ══════════════════════════════════════════════════════════════

def get_domain(url: str) -> str:
    """Ambil domain bersih dari URL (tanpa www.)."""
    try:
        netloc = urlparse(url).netloc
        return netloc.replace("www.", "")
    except Exception:
        return url


def tokenize(text: str) -> list:
    return re.findall(r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*", text)


def remove_stopwords(tokens: list) -> list:
    return [t for t in tokens if t.lower() not in STOPWORDS_ID]


def stem_indonesian(token: str) -> str:
    """
    Simple Indonesian stemmer using suffix removal only (safer, more reliable).
    Removes common suffixes: -kan, -an, -nya, -lah, -kah, -ku, -mu.
    """
    word = token.lower()
    
    # Avoid stemming very short words
    if len(word) <= 3:
        return word
    
    # Remove suffixes only (order matters) - suffix removal is safer and more reliable
    if word.endswith("nya"):
        word = word[:-3]
        return word if len(word) >= 3 else token.lower()
    
    if word.endswith("kan"):
        word = word[:-3]
        return word if len(word) >= 3 else token.lower()
    
    if word.endswith("lah"):
        word = word[:-3]
        return word if len(word) >= 3 else token.lower()
    
    if word.endswith("kah"):
        word = word[:-3]
        return word if len(word) >= 3 else token.lower()
    
    if word.endswith("an"):
        word = word[:-2]
        return word if len(word) >= 3 else token.lower()
    
    if word.endswith("ku"):
        word = word[:-2]
        return word if len(word) >= 3 else token.lower()
    
    if word.endswith("mu"):
        word = word[:-2]
        return word if len(word) >= 3 else token.lower()
    
    return word


def apply_stemming(tokens: list) -> list:
    """Apply stemming to a list of tokens."""
    return [stem_indonesian(t) for t in tokens]


@st.cache_data
def get_document_tokens(doc_id: str) -> tuple:
    """Cache tokenization for each document. Returns (raw_tokens, sw_removed, stemmed, sw_and_stemmed)."""
    doc = DOCUMENTS[doc_id]
    raw_tokens = tokenize(doc["teks"])
    sw_removed_tokens = remove_stopwords(raw_tokens)
    stemmed_tokens = apply_stemming(raw_tokens)
    sw_and_stemmed_tokens = apply_stemming(sw_removed_tokens)
    return raw_tokens, sw_removed_tokens, stemmed_tokens, sw_and_stemmed_tokens


@st.cache_data
def build_inverted_index(use_stopword: bool) -> dict:
    """
    Bangun inverted index dengan stemming.
    PENTING (IR theory): posisi token selalu mengacu ke posisi dalam dokumen ASLI
    (raw tokens), bukan posisi dalam token terfilter. Ini agar posisi konsisten
    dan valid untuk proximity/phrase queries.
    
    Stemming diterapkan SETELAH stopword removal untuk maximum effectiveness.
    """
    index = defaultdict(lambda: defaultdict(lambda: {"freq": 0, "positions": []}))
    for doc_id, doc in DOCUMENTS.items():
        raw_tokens = tokenize(doc["teks"])
        for pos, token in enumerate(raw_tokens):
            # Jika stopword removal aktif, skip stopword tetapi posisi tetap dari raw
            if use_stopword and token.lower() in STOPWORDS_ID:
                continue
            
            # Apply stemming untuk mendapatkan term canonical
            stemmed_token = stem_indonesian(token)
            
            index[stemmed_token][doc_id]["freq"] += 1
            index[stemmed_token][doc_id]["positions"].append(pos)
    # Convert all nested defaultdicts to regular dicts for pickling
    return {term: dict(postings) for term, postings in index.items()}


def fmt_posting(doc_id: str, freq: int, positions: list) -> str:
    pos_display = positions[:6]
    suffix = "..." if len(positions) > 6 else ""
    return f"<{doc_id}, {freq}, {pos_display}{suffix}>"


def fmt_inverted_list(postings: dict) -> str:
    parts = [
        fmt_posting(doc_id, postings[doc_id]["freq"], postings[doc_id]["positions"])
        for doc_id in sorted(postings.keys())
    ]
    return "   ".join(parts)


@st.cache_data
def build_incidence_matrix(index: dict) -> pd.DataFrame:
    terms = sorted(index.keys())
    rows = {term: {d: (1 if d in index[term] else 0) for d in DOC_IDS} for term in terms}
    df = pd.DataFrame(rows).T
    df.index.name = "Term"
    return df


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
                    "gunakan AND/OR sebelum kurung buka."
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


# ══════════════════════════════════════════════════════════════
# APP CONFIG & CACHED PRECOMPUTATION
# ══════════════════════════════════════════════════════════════
st.set_page_config(page_title="IR System - Kendaraan Listrik", layout="wide")

# All precomputation is cached — built once, reused across all reruns
idx_sw    = build_inverted_index(True)   # dengan stopword removal
idx_nosw  = build_inverted_index(False)  # tanpa stopword removal
mat_sw    = build_incidence_matrix(idx_sw)
mat_nosw  = build_incidence_matrix(idx_nosw)


@st.cache_data
def build_all_vocab_with_df():
    """Pre-compute vocabulary with document frequency for all dropdowns."""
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
    return sorted(set(list(idx_sw.keys()) + list(idx_nosw.keys())))


@st.cache_data
def get_all_matrix_terms():
    """Cache combined term list from both matrices for Tab 4 dropdown."""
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


# Pre-populate all cached lookups on app startup
vocab_info = build_all_vocab_with_df()
all_idx_terms = get_all_index_terms()
all_mat_terms = get_all_matrix_terms()
all_vocab = get_all_vocab_terms()
DOC_OPTIONS_PP = get_doc_options_pp()

# ══════════════════════════════════════════════════════════════
# HEADER
# ══════════════════════════════════════════════════════════════
# HEADER
# ══════════════════════════════════════════════════════════════

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Jumlah Dokumen",         len(DOC_IDS))
c2.metric("Term Unik (dengan SW)",  len(idx_sw))
c3.metric("Term Unik (tanpa SW)",   len(idx_nosw))
c4.metric("Casefolding",            "OFF")
c5.metric("Stemming",               "ON")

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


# ╔══════════════════════════════════════════════════════════╗
# ║  TAB 1 – DOKUMEN                                        ║
# ╚══════════════════════════════════════════════════════════╝
with tab1:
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
                stemmed_tokens = apply_stemming(raw_tokens)
                stemmed_unique = len(set(stemmed_tokens))
                st.metric("Token mentah",                len(raw_tokens))
                st.metric("Token setelah SW removal",    len(filt_tokens))
                st.metric("Token setelah Stemming",      len(stemmed_tokens))
                st.metric("Token Unik (Stemmed)",        stemmed_unique)
            with col_teks:
                st.markdown("**Isi Teks:**")
                st.write(doc["teks"])


# ╔══════════════════════════════════════════════════════════╗
# ║  TAB 2 – PRE-PROCESSING                                 ║
# ╚══════════════════════════════════════════════════════════╝
with tab2:
    st.subheader("Pre-processing")
    st.write(
        "Perbandingan hasil pre-processing antar dokumen. "
        "Tidak ada **casefolding** maupun **stemming**. "
        "Tokenisasi menggunakan regex `[A-Za-z0-9]+`."
    )

    # Dropdown dokumen — label bersih tanpa truncation "..."
    doc_sel = st.selectbox(
        "Pilih dokumen:",
        options=list(DOC_OPTIONS_PP.keys()),
        format_func=lambda d: DOC_OPTIONS_PP[d],
        key="pp_doc",
    )

    doc = DOCUMENTS[doc_sel]
    raw_tokens, sw_removed_tokens, stemmed_tokens, sw_and_stemmed_tokens = get_document_tokens(doc_sel)
    removed_tokens  = [t for t in raw_tokens if t.lower() in STOPWORDS_ID]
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
            if t.lower() not in STOPWORDS_ID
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
            if raw.lower() not in STOPWORDS_ID:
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


# ╔══════════════════════════════════════════════════════════╗
# ║  TAB 3 – INVERTED INDEX                                 ║
# ╚══════════════════════════════════════════════════════════╝
with tab3:
    st.subheader("Inverted Index")
    st.write(
        "Setiap term dipetakan ke **daftar dokumen** yang mengandungnya, "
        "beserta **frekuensi** kemunculan dan **posisi** token. "
        "Format posting: `<doc_id, frekuensi, [posisi]>`"
    )

    st.markdown("**🔎 Filter term (Pilih satu atau lebih):**")
    filt_terms = st.multiselect(
        "Pilih term untuk ditampilkan:",
        options=all_idx_terms,
        default=[],
        key="idx_filt",
    )

    # Jika tidak ada yang dipilih, tampilkan semua
    terms_to_display = filt_terms if filt_terms else all_idx_terms
    
    # Preset buttons untuk quick selection
    col_preset1, col_preset2, col_preset3, col_preset4 = st.columns(4)
    with col_preset1:
        if st.button("Lihat Semua", key="idx_preset_all", use_container_width=True):
            st.session_state.idx_filt = []
            st.rerun()
    with col_preset2:
        if st.button("Top 10 Frequent", key="idx_preset_top10", use_container_width=True):
            # Get top 10 most frequent terms
            top_10 = sorted(idx_sw.items(), key=lambda x: sum(v["freq"] for v in x[1].values()), reverse=True)[:10]
            st.session_state.idx_filt = [t[0] for t in top_10]
            st.rerun()
    with col_preset3:
        if st.button("Baterai & Listrik", key="idx_preset_energy", use_container_width=True):
            energy_terms = [t for t in all_idx_terms if any(x in t.lower() for x in ["baterai", "listrik", "energi", "charger"])]
            st.session_state.idx_filt = energy_terms
            st.rerun()
    with col_preset4:
        if st.button("Clear", key="idx_preset_clear", use_container_width=True):
            st.session_state.idx_filt = []
            st.rerun()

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
            st.warning("Tidak ada term yang cocok.")
        else:
            st.dataframe(df_a3, use_container_width=True, height=460)
            st.caption(f"Menampilkan {len(df_a3)} term")

    with col_b3:
        st.markdown("#### Versi B — Tanpa Stopword Removal")
        st.caption(f"Total term unik: **{len(idx_nosw)}**")
        df_b3 = build_index_df(idx_nosw, terms_to_display)
        if df_b3.empty:
            st.warning("Tidak ada term yang cocok.")
        else:
            st.dataframe(df_b3, use_container_width=True, height=460)
            st.caption(f"Menampilkan {len(df_b3)} term")

    st.divider()

    # ── DETAIL SATU TERM ──
    st.markdown("### Detail Satu Term")
    st.write(
        "Pilih satu term untuk melihat detail posting list lengkap per dokumen "
        "— termasuk frekuensi, posisi, dan preview teks."
    )

    # Gabungkan semua term dari kedua versi untuk dropdown
    all_terms = sorted(set(list(idx_sw.keys()) + list(idx_nosw.keys())))
    default_idx = all_terms.index("baterai") if "baterai" in all_terms else 0

    # Dropdown bersih — hanya tampilkan nama term
    term_sel = st.selectbox(
        "Pilih term:",
        options=all_terms,
        index=default_idx,
        key="idx_detail_term",
    )

    col_d_a, col_d_b = st.columns(2)

    def render_term_detail(col, index, versi_label):
        with col:
            st.markdown(f"**{versi_label}**")

            if term_sel not in index:
                st.info(
                    f"Term `{term_sel}` tidak ada dalam index versi ini "
                    f"(kemungkinan merupakan stopword yang dihapus)."
                )
                return

            postings = index[term_sel]
            n_docs   = len(postings)

            # Ringkasan
            st.success(
                f"Term **`{term_sel}`** ditemukan di **{n_docs}** dokumen"
            )

            # Inverted list lengkap
            st.markdown("**Inverted List:**")
            st.code(fmt_inverted_list(postings), language=None)

            # Tabel per dokumen
            st.markdown("**Posting per Dokumen:**")
            rows = []
            for doc_id in DOC_IDS:
                if doc_id in postings:
                    p = postings[doc_id]
                    rows.append({
                        "Dokumen":       doc_id,
                        "Judul":         DOCUMENTS[doc_id]["judul"],
                        "Frekuensi":     p["freq"],
                        "Posisi Token":  str(p["positions"]),
                        "Posting Entry": fmt_posting(doc_id, p["freq"], p["positions"]),
                    })
                else:
                    rows.append({
                        "Dokumen":       doc_id,
                        "Judul":         DOCUMENTS[doc_id]["judul"],
                        "Frekuensi":     0,
                        "Posisi Token":  "—",
                        "Posting Entry": f"(tidak ada di {doc_id})",
                    })

            df_detail = pd.DataFrame(rows)
            st.dataframe(df_detail, use_container_width=True, hide_index=True)

            # Preview per dokumen yang mengandung term
            st.markdown("**Preview Konteks dalam Dokumen:**")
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
                        f"Frekuensi: **{p['freq']}**  |  "
                        f"Posisi: `{p['positions'][:10]}{'...' if len(p['positions']) > 10 else ''}`"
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
                st.info("Term tidak ditemukan di dokumen manapun.")

    render_term_detail(col_d_a, idx_sw,   "Versi A — Dengan Stopword Removal")
    render_term_detail(col_d_b, idx_nosw, "Versi B — Tanpa Stopword Removal")


# ╔══════════════════════════════════════════════════════════╗
# ║  TAB 4 – INCIDENCE MATRIX                               ║
# ╚══════════════════════════════════════════════════════════╝
with tab4:
    st.subheader("Term-Document Incidence Matrix")
    st.write(
        "Tabel biner: **1** = term muncul di dokumen tersebut, **0** = tidak muncul. "
        "Digunakan sebagai representasi sederhana sebelum inverted index."
    )

    st.markdown("**🔎 Filter term (Pilih satu atau lebih):**")
    filt_mats = st.multiselect(
        "Pilih term untuk ditampilkan:",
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
            st.caption(f"Total term: {n_terms}")

            dm = matrix.copy()
            # Filter untuk term yang dipilih
            if terms_mat_display:
                dm = dm.loc[dm.index.isin(terms_mat_display)]

            if dm.empty:
                st.warning("Tidak ada term yang cocok.")
                return

            def style_cell(v):
                if v == 1:
                    return "background-color:#155724;color:white;font-weight:bold;text-align:center;"
                return "background-color:#1c1c1c;color:#555;text-align:center;"

            st.dataframe(dm.style.applymap(style_cell), use_container_width=True, height=460)

            tot1  = int(dm.values.sum())
            totc  = len(dm) * len(DOC_IDS)
            spars = (1 - tot1 / totc) * 100 if totc > 0 else 0
            s1, s2, s3 = col.columns(3)
            s1.metric("Cell = 1",  tot1)
            s2.metric("Cell = 0",  totc - tot1)
            s3.metric("Sparsity", f"{spars:.1f}%")

    render_matrix(col_m_a, mat_sw,   "Versi A — Dengan Stopword Removal",  len(idx_sw))
    render_matrix(col_m_b, mat_nosw, "Versi B — Tanpa Stopword Removal",   len(idx_nosw))

    st.divider()

    st.markdown("### Term Unik per Dokumen (Perbandingan)")
    chart_rows = []
    for d in DOC_IDS:
        chart_rows.append({
            "Dokumen":           d,
            "Versi A (dgn SW)":  int(mat_sw[d].sum()),
            "Versi B (tanpa SW)": int(mat_nosw[d].sum()),
        })
    st.bar_chart(pd.DataFrame(chart_rows).set_index("Dokumen"))


# ╔══════════════════════════════════════════════════════════╗
# ║  TAB 5 – BOOLEAN QUERY                                  ║
# ╚══════════════════════════════════════════════════════════╝
with tab5:
    st.subheader("Boolean Query Builder")
    st.write(
        "Bangun query Boolean dengan memilih term dan operator dari dropdown — "
        "tanpa perlu mengetik manual. "
        "Urutan presedensi: **`()`** > **`NOT`** > **`AND`** > **`OR`**."
    )

    # ── Session state ──────────────────────────────────────
    if "bq_tokens" not in st.session_state:
        st.session_state["bq_tokens"] = []

    # ── Vocabulary dengan df (document frequency) ──────────
    # Vocabulary sudah di-cache di app config section
    
    # Label dropdown: "baterai  (df=3)" — user langsung tahu punya hasil
    # Term dengan df=0 di Versi A (stopword) diberi tanda khusus
    def _vocab_label(t):
        df = vocab_info[t]["df_sw"]
        if df == 0:
            return f"{t}  [df=0 — hanya ada di Versi B]"
        return f"{t}  (df={df})"

    # ── Presets ────────────────────────────────────────────
    # Semua preset di bawah telah diverifikasi menghasilkan dokumen yang cocok
    PRESETS = [
        # ── 3 Contoh Terverifikasi ──
        # Query 1: AND + NOT → doc1, doc2, doc3
        ("baterai AND Tesla NOT PLN",        ["baterai", "AND", "Tesla", "NOT", "PLN"]),
        # Query 2: AND + NOT (klaster berbeda) → doc4, doc5
        ("PLN AND SPKLU NOT Tesla",          ["PLN", "AND", "SPKLU", "NOT", "Tesla"]),
        # Query 3: AND + AND + NOT → doc1, doc3
        ("Tesla AND baterai AND nikel",      ["Tesla", "AND", "baterai", "AND", "nikel"]),
        # ── Preset tambahan ──
        ("baterai AND Tesla",               ["baterai", "AND", "Tesla"]),
        ("nikel AND Tesla",                  ["nikel", "AND", "Tesla"]),
        ("PLN AND infrastruktur",            ["PLN", "AND", "infrastruktur"]),
        ("Tesla AND Indonesia NOT PLN",      ["Tesla", "AND", "Indonesia", "NOT", "PLN"]),
        ("lingkungan AND emisi NOT PLN",     ["lingkungan", "AND", "emisi", "NOT", "PLN"]),
    ]

    # Pisahkan 3 contoh terverifikasi dari preset lainnya
    VERIFIED_PRESETS   = PRESETS[:3]
    ADDITIONAL_PRESETS = PRESETS[3:]

    st.markdown("### Contoh Query Terverifikasi")
    st.caption(
        "Ketiga query di bawah telah diverifikasi menghasilkan dokumen yang cocok. "
        "Klik untuk langsung mengisi query builder."
    )

    # Tabel penjelasan
    verified_info = [
        {
            "Query":              "baterai AND Tesla NOT PLN",
            "Operator":          "AND, NOT",
            "Dokumen Cocok":     "doc1, doc2, doc3",
            "Penjelasan":        "Dokumen yang membahas baterai DAN Tesla, tapi BUKAN PLN",
        },
        {
            "Query":              "PLN AND SPKLU NOT Tesla",
            "Operator":          "AND, NOT",
            "Dokumen Cocok":     "doc4, doc5",
            "Penjelasan":        "Dokumen infrastruktur PLN/SPKLU, bukan yang membahas Tesla",
        },
        {
            "Query":              "Tesla AND baterai AND nikel",
            "Operator":          "AND, AND",
            "Dokumen Cocok":     "doc1, doc3",
            "Penjelasan":        "Dokumen yang membahas Tesla, baterai, DAN nikel sekaligus",
        },
    ]
    st.dataframe(pd.DataFrame(verified_info), use_container_width=True, hide_index=True)

    vcols = st.columns(3)
    for i, (plabel, ptoks) in enumerate(VERIFIED_PRESETS):
        if vcols[i].button(f"Coba: {plabel}", key=f"vpreset_{i}", use_container_width=True, type="primary"):
            st.session_state["bq_tokens"] = ptoks.copy()
            st.rerun()

    st.divider()
    st.markdown("**Preset lainnya:**")
    preset_cols = st.columns(4)
    for i, (plabel, ptoks) in enumerate(ADDITIONAL_PRESETS):
        if preset_cols[i % 4].button(plabel, key=f"preset_{i}", use_container_width=True):
            st.session_state["bq_tokens"] = ptoks.copy()
            st.rerun()

    st.divider()

    # ══════════════════════════════════════════════════════
    # QUERY DISPLAY — token badges
    # ══════════════════════════════════════════════════════
    st.markdown("### Query yang Dibangun")

    tokens = st.session_state["bq_tokens"]

    if tokens:
        badge_parts = []
        for tok in tokens:
            if tok == "AND":
                s = ("background:#1a5c38;color:white;padding:5px 14px;"
                     "border-radius:6px;font-weight:bold;margin:3px;"
                     "display:inline-block;font-family:monospace;font-size:0.9em")
            elif tok == "OR":
                s = ("background:#7a4500;color:white;padding:5px 14px;"
                     "border-radius:6px;font-weight:bold;margin:3px;"
                     "display:inline-block;font-family:monospace;font-size:0.9em")
            elif tok == "NOT":
                s = ("background:#6b1a1a;color:white;padding:5px 14px;"
                     "border-radius:6px;font-weight:bold;margin:3px;"
                     "display:inline-block;font-family:monospace;font-size:0.9em")
            elif tok in ("(", ")"):
                s = ("background:#2d4a7a;color:#aed4ff;padding:5px 12px;"
                     "border-radius:6px;font-weight:bold;margin:3px;"
                     "display:inline-block;font-family:monospace;font-size:1.1em")
            else:
                # term — merah jika df=0 di Versi A (tidak akan menemukan dokumen)
                df_tok = vocab_info.get(tok, {}).get("df_sw", 0)
                if df_tok == 0:
                    s = ("background:#5c1a1a;color:#ff9999;padding:5px 14px;"
                         "border-radius:6px;margin:3px;border:1px dashed #ff6666;"
                         "display:inline-block;font-family:monospace;font-size:0.9em")
                    badge_parts.append(f'<span style="{s}" title="df=0 di Versi A">{tok} (!)</span>')
                    continue
                else:
                    s = ("background:#1c3a5e;color:#7ec8e3;padding:5px 14px;"
                         "border-radius:6px;margin:3px;"
                         "display:inline-block;font-family:monospace;font-size:0.9em")
            badge_parts.append(f'<span style="{s}">{tok}</span>')

        badges_html = (
            '<div style="padding:14px;background:#111827;border-radius:10px;'
            'border:1px solid #374151;margin-bottom:6px;line-height:2.2">'
            + " ".join(badge_parts)
            + "</div>"
        )
        st.markdown(badges_html, unsafe_allow_html=True)
        q_val = " ".join(tokens)
        st.caption(f"String query: `{q_val}`")
    else:
        st.info("Query masih kosong. Gunakan builder di bawah untuk menambah term dan operator.")
        q_val = ""

    st.divider()

    # ══════════════════════════════════════════════════════
    # BUILDER CONTROLS
    # ══════════════════════════════════════════════════════
    st.markdown("### Builder")

    # ── Tambah Term ───────────────────────────────────────
    st.markdown("**Tambah Term**")
    st.caption(
        "Sistem **case-sensitive** — `baterai` ≠ `Baterai`. "
        "Angka **(df=N)** menunjukkan di berapa dokumen term itu muncul di Versi A. "
        "Pilih term dengan df > 0 agar query menghasilkan dokumen."
    )
    tc1, tc2 = st.columns([5, 1])
    with tc1:
        PLACEHOLDER = "— pilih term (df = jumlah dokumen) —"
        term_choice = st.selectbox(
            "Pilih term:",
            options=[PLACEHOLDER] + all_vocab,
            format_func=lambda t: PLACEHOLDER if t == PLACEHOLDER else _vocab_label(t),
            key="bq_term_pick",
            label_visibility="collapsed",
        )
    with tc2:
        add_term_btn = st.button(
            "+ Tambah", key="bq_add_term",
            use_container_width=True, type="primary",
        )

    # Peringatan jika term yang dipilih df=0 di Versi A
    if term_choice != PLACEHOLDER:
        df_selected = vocab_info[term_choice]["df_sw"]
        if df_selected == 0:
            st.warning(
                f"Term **`{term_choice}`** tidak ada di Versi A (Dengan Stopword Removal) — "
                f"df=0. Query ini hanya akan menghasilkan dokumen di Versi B. "
                f"Cek apakah ada varian huruf kecil yang lebih tepat."
            )
        else:
            st.info(
                f"Term **`{term_choice}`** ada di **{df_selected} dokumen** "
                f"(Versi A). df_nosw={vocab_info[term_choice]['df_nosw']}."
            )

    if add_term_btn and term_choice != PLACEHOLDER:
        st.session_state["bq_tokens"].append(term_choice)
        st.rerun()

    # ── Tambah Operator ───────────────────────────────────
    st.markdown("**Tambah Operator**")
    op_c1, op_c2, op_c3, op_c4, op_c5 = st.columns(5)
    _OPS = [
        (op_c1, "AND",  "bq_op_and"),
        (op_c2, "OR",   "bq_op_or"),
        (op_c3, "NOT",  "bq_op_not"),
        (op_c4, "(",    "bq_op_lp"),
        (op_c5, ")",    "bq_op_rp"),
    ]
    for _col, _lbl, _key in _OPS:
        if _col.button(_lbl, key=_key, use_container_width=True):
            st.session_state["bq_tokens"].append(_lbl)
            st.rerun()

    # ── Edit / Hapus ──────────────────────────────────────
    st.markdown("**Edit Query**")
    ec1, ec2, ec3 = st.columns([1, 2, 1])

    if ec1.button("Hapus Terakhir", key="bq_back", use_container_width=True):
        if st.session_state["bq_tokens"]:
            st.session_state["bq_tokens"].pop()
            st.rerun()

    if tokens:
        tok_options = [f"[{i}] {t}" for i, t in enumerate(tokens)]
        with ec2:
            tok_to_del = st.selectbox(
                "Hapus token tertentu:",
                options=["— pilih token —"] + tok_options,
                key="bq_del_sel",
            )
        with ec3:
            st.write("")
            if st.button("Hapus Token Ini", key="bq_del_btn", use_container_width=True):
                if tok_to_del != "— pilih token —":
                    del_idx = int(tok_to_del.split("]")[0].replace("[", ""))
                    st.session_state["bq_tokens"].pop(del_idx)
                    st.rerun()

    if st.button("Hapus Semua", key="bq_clear", use_container_width=False):
        st.session_state["bq_tokens"] = []
        st.rerun()

    st.divider()

    # Peringatan proaktif jika ada term dengan df=0 di query aktif
    if tokens:
        zero_df_terms = [
            t for t in tokens
            if t not in ("AND", "OR", "NOT", "(", ")")
            and vocab_info.get(t, {}).get("df_sw", 0) == 0
        ]
        if zero_df_terms:
            st.error(
                f"Query mengandung term yang **tidak ditemukan di Versi A** (df=0): "
                f"`{'`, `'.join(zero_df_terms)}`.  \n"
                f"Sistem **case-sensitive** — cek apakah ada varian huruf kecil di dropdown "
                f"(contoh: `Baterai` ≠ `baterai`). Query kemungkinan besar menghasilkan 0 dokumen di Versi A."
            )

    # ══════════════════════════════════════════════════════
    # JALANKAN
    # ══════════════════════════════════════════════════════
    run = st.button("Jalankan Query", type="primary", use_container_width=True, key="bq_run")

    if run:
        if not tokens:
            st.warning("Query masih kosong. Tambahkan term terlebih dahulu.")
        else:
            # ── Validasi urutan token ─────────────────────────
            val_errors = validate_query_tokens(tuple(tokens))
            if val_errors:
                st.error("Query tidak valid — perbaiki sebelum menjalankan:")
                for err in val_errors:
                    st.markdown(f"- {err}")
            else:
                q_val       = " ".join(tokens)
                query_terms = extract_query_terms(q_val)
                res_sw,   steps_sw   = boolean_query(q_val, idx_sw)
                res_nosw, steps_nosw = boolean_query(q_val, idx_nosw)


                st.divider()
                st.markdown(f"### Hasil untuk query: `{q_val}`")
                sum_a, sum_b = st.columns(2)
                sum_a.metric("Versi A — dokumen ditemukan", len(res_sw))
                sum_b.metric("Versi B — dokumen ditemukan", len(res_nosw))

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
                    """Warna sel: 1=hijau, 0=abu. Baris terakhir=biru tua."""
                    def cell_color(v):
                        if v == 1:
                            return "background:#155724;color:white;text-align:center;font-weight:bold"
                        if v == 0:
                            return "background:#1c1c1c;color:#555;text-align:center"
                        return ""
                    styled = df.style
                    for d in DOC_IDS:
                        if d in df.columns:
                            styled = styled.applymap(cell_color, subset=[d])
                    def hl_last(row):
                        if row.name == len(df) - 1:
                            return ["background:#0d3349;color:white;font-weight:bold"] * len(row)
                        return [""] * len(row)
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
                                    return "background:#155724;color:white;text-align:center;font-weight:bold"
                                if v == 0:
                                    return "background:#1c1c1c;color:#555;text-align:center"
                                return ""
                            s = df.style
                            for d in DOC_IDS:
                                if d in df.columns:
                                    s = s.applymap(cc, subset=[d])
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
                                row["Hasil Dokumen"] = docs_in if docs_in else "Tidak ada"
                                tbl.append(row)
                            df_pem = pd.DataFrame(tbl)
                            st.dataframe(style_bin_df(df_pem), use_container_width=True, hide_index=True)
                            st.caption(
                                "Baris terakhir (biru tua) = hasil akhir query. "
                                "Kolom doc1..doc5 = vektor biner per dokumen."
                            )

                        # ── 4. ANALISIS HASIL ────────────────────────
                        st.markdown("#### 4. Analisis Hasil")
                        final_docs = sorted(result_set)

                        if steps:
                            ped = build_pedagogical(steps)
                            for pr in ped:
                                docs_in = sorted(d for d in DOC_IDS if pr["bits"][d] == 1)
                                docs_str = ", ".join(docs_in) if docs_in else "tidak ada dokumen"

                                if pr["is_final"]:
                                    st.markdown(
                                        f"**Hasil Akhir:** Operasi `{pr['komponen']}` "
                                        f"menghasilkan vektor `{pr['vec']}`. "
                                        f"Dokumen yang relevan: **{docs_str}**."
                                    )
                                elif pr["komponen"].startswith("NOT "):
                                    st.markdown(
                                        f"- `{pr['komponen']}` = `{pr['vec']}` "
                                        f"({pr['keterangan']}). Dokumen lolos: {docs_str}."
                                    )
                                elif pr["komponen"] in ("AND", "OR") or any(
                                    op in pr["komponen"] for op in ("AND", "OR")
                                ):
                                    st.markdown(
                                        f"- Operasi `{pr['komponen']}` ({pr['keterangan']}) "
                                        f"= `{pr['vec']}`. Dokumen lolos: {docs_str}."
                                    )
                                else:
                                    st.markdown(
                                        f"- Term `{pr['komponen']}` = `{pr['vec']}`. "
                                        f"Ditemukan di: {docs_str}."
                                    )

                            if not final_docs:
                                st.markdown(
                                    f"**Tidak ada dokumen yang memenuhi seluruh syarat query.** "
                                    f"Salah satu operan menghasilkan vektor nol "
                                    f"(`{'0' * len(DOC_IDS)}`), sehingga hasil AND = nol."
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
                            doc    = DOCUMENTS[doc_id]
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
