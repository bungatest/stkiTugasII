# ══════════════════════════════════════════════════════════════
# CONFIGURATION - Stopwords & Documents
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
