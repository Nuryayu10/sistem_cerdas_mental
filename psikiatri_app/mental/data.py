# --- DATASET PENYAKIT (VERSI LENGKAP) ---
PENYAKIT = {
    "P01": {
        "nama": "Depresi Klinis (Major Depressive Disorder)",
        "definisi": "Gangguan suasana hati yang menyebabkan perasaan sedih, kosong, atau putus asa yang mendalam dan hilangnya minat pada aktivitas secara persisten selama minimal 2 minggu.",
        "solusi": "Terapi Perilaku Kognitif (CBT), olahraga teratur, dukungan sosial, gaya hidup sehat, dan konsultasi dengan psikolog atau psikiater untuk terapi farmakologi jika diperlukan.",
        "gejala_terkait": ["G01", "G02", "G09", "G10"],
        "artikel_lengkap": "Depresi bukan sekadar kesedihan biasa. Penderita seringkali merasa bersalah tanpa alasan, mengalami perubahan berat badan yang drastis, hingga memiliki pikiran untuk menyakiti diri sendiri. Intervensi dini melalui konseling sangat membantu mencegah perburukan gejala."
    },
    "P02": {
        "nama": "Gangguan Kecemasan Umum (GAD)",
        "definisi": "Kekhawatiran dan kecemasan kronis, berlebihan, dan tidak realistis terhadap berbagai hal dalam kehidupan sehari-hari yang berlangsung hampir setiap hari selama minimal 6 bulan.",
        "solusi": "Teknik relaksasi/mindfulness, terapi CBT, manajemen stres, pembatasan konsumsi kafein/alkohol, dan konsultasi medis.",
        "gejala_terkait": ["G03", "04", "G09"],
        "artikel_lengkap": "GAD membuat penderitanya selalu mengantisipasi bencana dan terlalu mengkhawatirkan uang, kesehatan, keluarga, atau pekerjaan. Gejala fisik sering menyertai, seperti otot tegang, gemetar, keringat dingin, dan jantung berdebar."
    },
    "P03": {
        "nama": "PTSD (Post-Traumatic Stress Disorder)",
        "definisi": "Gangguan kesehatan mental yang dipicu oleh peristiwa menakutkan atau traumatis, baik yang dialami sendiri maupun disaksikan secara langsung.",
        "solusi": "Terapi EMDR (Eye Movement Desensitization and Reprocessing), konseling trauma berkelanjutan (TF-CBT), dan dukungan kelompok pendukung (support group).",
        "gejala_terkait": ["G05", "G06"],
        "artikel_lengkap": "Penderita PTSD sering kali terjebak dalam ingatan masa lalu melalui 'flashback' atau mimpi buruk. Mereka mengalami tingkat stres yang tinggi saat berhadapan dengan pemicu (trigger) yang mengingatkan mereka pada kejadian trauma tersebut."
    },
    "P04": {
        "nama": "OCD (Obsessive-Compulsive Disorder)",
        "definisi": "Gangguan kronis di mana seseorang memiliki pikiran obsesif (tidak terkendali dan berulang) yang mendorongnya untuk melakukan perilaku kompulsif (secara berulang-ulang).",
        "solusi": "Terapi Pemaparan dan Pencegahan Respons (ERP), manajemen stres, dan terapi perilaku kognitif (CBT).",
        "gejala_terkait": ["G07", "G08"],
        "artikel_lengkap": "Obsesi adalah pikiran negatif yang memicu cemas ekstrim (misal: takut terkena kuman). Kompulsi adalah ritual yang *harus* dilakukan untuk meredakan cemas tersebut (misal: mencuci tangan 20 kali). Siklus ini sangat menyita waktu dan mengganggu produktivitas."
    },
    "P05": {
        "nama": "Gangguan Bipolar",
        "definisi": "Gangguan mental yang ditandai dengan perubahan suasana hati, energi, kadar aktivitas, dan kemampuan menjalankan tugas sehari-hari secara ekstrem.",
        "solusi": "Stabilisator mood (mood stabilizer) dari psikiater, rutinitas tidur yang sangat ketat, psikoterapi, dan pemantauan berkala.",
        "gejala_terkait": ["G11", "G12"],
        "artikel_lengkap": "Bipolar melibatkan dua fase utama: Fase Mania (suasana hati sangat meluap-luap, impulsif, tidak butuh tidur) dan Fase Depresif (lesu, sedih mendalam, kehilangan motivasi). Penanganan tanpa obat (psikofarmaka) sangat sulit untuk gangguan ini."
    },
    "P06": {
        "nama": "Skizofrenia",
        "definisi": "Gangguan mental berat dan kronis yang memengaruhi cara seseorang berpikir, merasa, dan berperilaku, di mana penderita tampak seperti kehilangan hubungan dengan realitas.",
        "solusi": "Penanganan medis segera melalui obat antipsikotik, terapi psikososial, dan pendampingan keluarga yang intensif dan suportif.",
        "gejala_terkait": ["G13", "G14"],
        "artikel_lengkap": "Gejala skizofrenia terbagi menjadi gejala positif (halusinasi pendengaran/visual dan delusi) serta gejala negatif (menarik diri dari sosial, emosi datar). Dukungan kepatuhan minum obat adalah kunci utama pemulihan."
    },
    "P07": {
        "nama": "ADHD (Attention Deficit Hyperactivity Disorder)",
        "definisi": "Gangguan neurodevelopmental yang ditandai dengan pola kurangnya perhatian (inattentiveness) dan/atau hiperaktivitas-impulsivitas yang tidak sesuai dengan usia perkembangan.",
        "solusi": "Pelatihan manajemen waktu, modifikasi perilaku, terapi okupasi, dan medikasi stimulan/non-stimulan atas pengawasan dokter.",
        "gejala_terkait": ["G15", "G16"],
        "artikel_lengkap": "ADHD bukan sekadar 'nakal' atau 'malas'. Ini melibatkan perbedaan struktur fungsi otak dalam mengatur fokus dan kontrol diri. Pada orang dewasa, ADHD sering bermanifestasi sebagai kesulitan mengorganisasi tugas dan menunda pekerjaan."
    },
    "P08": {
        "nama": "Gangguan Kecemasan Sosial (Social Anxiety Disorder)",
        "definisi": "Ketakutan yang intens dan persisten terhadap situasi sosial di mana seseorang merasa diperhatikan, dinilai, atau dihakimi oleh orang lain.",
        "solusi": "Terapi paparan (exposure therapy) bertahap, pelatihan keterampilan sosial, dan terapi CBT.",
        "gejala_terkait": ["G17", "G18"],
        "artikel_lengkap": "SAD jauh lebih berat daripada sifat pemalu biasa. Penderita mengalami kecemasan fisik hebat (gemetar, wajah memerah, mual) sebelum atau selama situasi sosial, yang memicu mereka untuk menarik diri sepenuhnya dari lingkungan luar."
    }
}

# --- DATASET GEJALA ---
GEJALA = {
    "G01": "Perasaan sedih, kosong, atau putus asa secara terus-menerus.",
    "G02": "Kehilangan minat pada hobi yang biasanya sangat disukai.",
    "G03": "Rasa cemas atau tegang yang berlebihan hampir setiap hari.",
    "G04": "Mudah merasa gelisah, gugup, atau tidak bisa rileks.",
    "G05": "Mengalami kilas balik (flashback) kejadian masa lalu yang traumatis.",
    "G06": "Menghindari tempat, benda, atau orang yang mengingatkan pada trauma.",
    "G07": "Memiliki pikiran obsesif berulang yang mengganggu (misal: takut kuman).",
    "G08": "Melakukan tindakan kompulsif (misal: mencuci tangan berkali-kali).",
    "G09": "Mengalami gangguan tidur (insomnia berat atau terlalu banyak tidur).",
    "G10": "Merasa kelelahan ekstrem atau tidak bertenaga sepanjang hari.",
    "G11": "Perubahan mood sangat drastis (sangat gembira kemudian sangat sedih).",
    "G12": "Merasa sangat berenergi, bicara cepat, kurang tidur selama beberapa hari (Mania).",
    "G13": "Mendengar suara atau melihat sesuatu yang sebenarnya tidak ada (Halusinasi).",
    "G14": "Memiliki keyakinan kuat pada hal yang tidak nyata (Delusi/Waham).",
    "G15": "Sangat kesulitan mempertahankan fokus pada satu tugas atau mudah terdistraksi.",
    "G16": "Sering bertindak impulsif, menyela pembicaraan, atau tidak bisa diam.",
    "G17": "Ketakutan luar biasa saat harus berinteraksi sosial atau tampil di publik.",
    "G18": "Menghindari acara kumpul-kumpul karena takut dihakimi atau dipermalukan."
}