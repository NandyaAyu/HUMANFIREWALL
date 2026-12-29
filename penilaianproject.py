from skenario_mudah import SKENARIO_MUDAH
from skenario_sedang import SKENARIO_SEDANG
from skenario_sulit import SKENARIO_SULIT

LEVEL = {
    "mudah": {"nama": "Mudah", "skenario": SKENARIO_MUDAH,
              "deskripsi": "Untuk pemula. Kenali satu risiko yang kelihatan jelas."},
    "sedang": {"nama": "Sedang", "skenario": SKENARIO_SEDANG,
               "deskripsi": "Sambungkan beberapa petunjuk sebelum bertindak."},
    "sulit": {"nama": "Sulit", "skenario": SKENARIO_SULIT,
              "deskripsi": "Info belum lengkap. Tentukan prioritasmu."},
}

SEMUA_SKENARIO = SKENARIO_MUDAH + SKENARIO_SEDANG + SKENARIO_SULIT


# ==========================================
# 1. DAFTAR NAMA TEMA
# ==========================================

ALIAS_TEMA = {
    "Scam": "Penipuan Digital",
    "Penipuan": "Penipuan Digital",
    "Penipuan Digital": "Penipuan Digital",

    "Phishing": "Phishing",

    "Privasi": "Privasi Data",
    "Privasi Data": "Privasi Data",

    "Password": "Kata Sandi",
    "Kata Sandi": "Kata Sandi",

    "Incident Reporting": "Pelaporan Insiden",
    "Pelaporan Insiden": "Pelaporan Insiden"
}


def normalisasi_tema(tema):
    return ALIAS_TEMA.get(tema, tema)


# ==========================================
# 1B. REAKSI WALLY BERDASARKAN SKOR  (BARU)
# ==========================================
# Fungsi ini menentukan warna kotak (kelas CSS), emoji,
# dan kalimat dari Wally sesuai skor jawaban (0 sampai 3).

def tentukan_reaksi(skor):

    if skor == 3:
        return {
            "kelas": "skor-tinggi", "emoji": "😸",      # hijau
            
            "pesan": "Wally bangga sama kamu! Keputusanmu tepat banget."
        }

    elif skor == 2:
        return {
            "kelas": "skor-sedang",      # kuning
        
            "emoji": "😺", "pesan": "Hampir tepat! Wally masih melihat celah kecil di jawabanmu."
        }

    elif skor == 1:
        return {
            "kelas": "skor-sedang",      # kuning
            
            "emoji": "😿", "pesan": "Hmm, Wally mulai khawatir. Masih banyak yang bisa diperbaiki."
        }

    else:
        return {
            "kelas": "skor-rendah", "emoji": "🙀",      # merah
            "pesan": "Waspada! Wally cemas, jawaban ini berisiko tinggi."
        }


# ==========================================
# 2. MENGAMBIL SKOR DAN ALASAN JAWABAN
# ==========================================

def get_feedback_skenario(id_skenario, jawaban):

    for skenario in SEMUA_SKENARIO:

        if skenario["id"] == id_skenario:

            pilihan = skenario["pilihan"]

            if jawaban not in pilihan:
                raise ValueError("Pilihan jawaban tidak tersedia.")

            data_jawaban = pilihan[jawaban]

            # Mencari pilihan dengan skor tertinggi (jawaban paling tepat)
            huruf_terbaik, data_terbaik = max(
                pilihan.items(),
                key=lambda item: item[1]["skor"]
            )

            return {
                "id": id_skenario,
                "tema": normalisasi_tema(skenario["tema"]),
                "judul": skenario["judul"],
                "jawaban": jawaban,
                "teks_jawaban": data_jawaban["teks"],
                "skor": data_jawaban["skor"],
                "alasan": data_jawaban["alasan"],
                "reaksi": tentukan_reaksi(data_jawaban["skor"]),
                "jawaban_terbaik": huruf_terbaik,
                "teks_terbaik": data_terbaik["teks"]
            }

    raise ValueError("ID skenario tidak ditemukan.")


# ==========================================
# 3. MENGHITUNG SKOR MENTAH
# ==========================================

def hitung_skor_mentah(jawaban_user):

    total_skor = 0

    for id_skenario, jawaban in jawaban_user.items():

        hasil = get_feedback_skenario(
            int(id_skenario),
            jawaban
        )

        total_skor += hasil["skor"]

    return total_skor


# ==========================================
# 4. MENGHITUNG SKOR SETIAP TEMA
# ==========================================

def hitung_skor_tema(jawaban_user, daftar):

    hasil_tema = {}

    # Menyiapkan data untuk setiap tema
    for skenario in daftar:

        tema = normalisasi_tema(skenario["tema"])

        if tema not in hasil_tema:
            hasil_tema[tema] = {
                "skor_mentah": 0,
                "skor_maksimal": 0,
                "jumlah_terjawab": 0
            }

        hasil_tema[tema]["skor_maksimal"] += 3

    # Menghitung skor jawaban
    for id_skenario, jawaban in jawaban_user.items():

        hasil = get_feedback_skenario(
            int(id_skenario),
            jawaban
        )

        tema = hasil["tema"]

        hasil_tema[tema]["skor_mentah"] += hasil["skor"]
        hasil_tema[tema]["jumlah_terjawab"] += 1

    # Mengonversi skor setiap tema menjadi bilangan bulat
    for tema, data in hasil_tema.items():

        if data["skor_maksimal"] > 0:

            data["nilai"] = int(
                (data["skor_mentah"] / data["skor_maksimal"]) * 100 + 0.5
            )

        else:
            data["nilai"] = 0

    return hasil_tema


# ==========================================
# 5. MENENTUKAN PROFIL PENGGUNA
# ==========================================

# (nama, deskripsi, gambar), urut dari nilai terendah ke tertinggi
PROFIL = {
    "mudah": [
        ("Si Mudah Percaya", "Klik dulu, mikir belakangan. Yuk biasakan cek ulang.", "si-mudah-percaya"),
        ("Si Baik Hati yang Gampang Panik", "Peduli dan sigap bantu, tapi panik saat didesak.", "si-baik-hati-panik"),
        ("Si Cuek Aman", "Santai dan tampaknya aman, tapi kadang lengah.", "si-cuek-aman"),
        ("Detektif Setengah Jalan", "Sudah curiga, tapi masih ada yang lolos.", "detektif"),
        ("Benteng Baja", "Serangan apa pun mental. Nol klik sembarangan.", "benteng-baja")],
    "sedang": [
        ("Si Pemakan Umpan", "Cerita yang rapi masih gampang memancingmu.", "umpan"),
        ("Si Masih Ragu-Ragu", "Sudah merasa ada yang aneh, tapi belum tahu harus apa.", "ragu"),
        ("Si Santai Ngopi", "Dasarnya paham, tapi petunjuk kecil sering terlewat.", "kopi"),
        ("Pemburu Petunjuk", "Jeli menyambungkan petunjuk. Tinggal sedikit lagi!", "penyelidik"),
        ("Radar Anti Tipu", "Semua sinyal bahaya tertangkap radarmu.", "radar")],
    "sulit": [
        ("Si Terjebak Dilema", "Tekanan membuatmu memilih jalan yang berisiko.", "kotak"),
        ("Agen Magang", "Berani bertindak, tapi prioritasnya masih perlu dilatih.", "agen"),
        ("Penjaga Siaga", "Cukup sigap, walau kadang ada dampak yang terlewat.", "penjaga"),
        ("Ninja Siber", "Cepat, tenang, dan hampir selalu tepat.", "ninja"),
        ("Mahaguru Keamanan", "Kamu menimbang semuanya dengan sempurna.", "mahaguru")],
}

BATAS_NILAI = [35, 55, 70, 85]


def posisi_profil(nilai):
    return sum(nilai >= batas for batas in BATAS_NILAI)


# ==========================================
# 6. REKOMENDASI SETIAP TEMA
# ==========================================

REKOMENDASI_TEMA = {

    "Penipuan Digital": [
        "Jangan mudah percaya hadiah atau promo yang terdengar terlalu menggiurkan.",
        "Periksa identitas pengirim sebelum mengikuti instruksi atau mengirim uang.",
        "Jangan melakukan pembayaran atau deposit sebelum memastikan keabsahan layanan."
    ],

    "Phishing": [
        "Periksa alamat situs sebelum memasukkan informasi akun.",
        "Hindari membuka tautan mencurigakan dari pesan atau email yang tidak dikenal.",
        "Akses layanan melalui situs atau aplikasi resmi."
    ],

    "Privasi Data": [
        "Pikirkan kembali informasi pribadi sebelum mengunggahnya ke media sosial.",
        "Jangan membagikan kode OTP atau informasi rahasia kepada orang lain.",
        "Periksa kembali penerima sebelum mengirim dokumen atau informasi pribadi."
    ],

    "Kata Sandi": [
        "Gunakan kata sandi yang berbeda untuk setiap akun penting.",
        "Aktifkan autentikasi dua faktor jika tersedia.",
        "Jangan pernah memberikan kata sandi atau kode OTP kepada orang lain."
    ],

    "Pelaporan Insiden": [
        "Segera laporkan kejadian mencurigakan kepada pihak yang bertanggung jawab.",
        "Simpan informasi kejadian yang diperlukan sebagai bahan laporan.",
        "Jangan mengabaikan aktivitas atau permintaan akses yang tidak wajar."
    ]
}


# ==========================================
# 7. MEMBUAT HASIL PENILAIAN AKHIR
# ==========================================

def generate_result(jawaban_user, level):

    daftar = LEVEL[level]["skenario"]
    id_level = {str(item["id"]) for item in daftar}

    # Hanya jawaban dari level yang dimainkan yang dihitung
    jawaban_user = {k: v for k, v in jawaban_user.items() if k in id_level}

    skor_mentah = hitung_skor_mentah(jawaban_user)

    skor_maksimal = len(daftar) * 3

    # Menghitung nilai akhir menjadi bilangan bulat
    if skor_maksimal > 0:

        nilai_akhir = int(
            (skor_mentah / skor_maksimal) * 100 + 0.5
        )

    else:
        nilai_akhir = 0

    # Menghitung nilai masing-masing tema
    hasil_tema = hitung_skor_tema(jawaban_user, daftar)

    # Menentukan profil pengguna
    posisi = posisi_profil(nilai_akhir)
    profil, deskripsi, gambar = PROFIL[level][posisi]

    # Mengumpulkan alasan setiap jawaban
    detail_jawaban = []

    for id_skenario, jawaban in jawaban_user.items():

        hasil = get_feedback_skenario(
            int(id_skenario),
            jawaban
        )

        detail_jawaban.append(hasil)

    # Mengurutkan rekap berdasarkan nomor skenario (1 sampai 15)
    detail_jawaban.sort(key=lambda item: item["id"])

    
    # Mengambil rekomendasi berdasarkan skor setiap tema
    rekomendasi = {}

    for tema, data in hasil_tema.items():

        skor = data["skor_mentah"]

        daftar_rekomendasi = REKOMENDASI_TEMA.get(
            tema,
            [
                "Pelajari kembali risiko keamanan pada tema ini.",
                "Biasakan memeriksa informasi sebelum mengambil tindakan.",
                "Terapkan kebiasaan keamanan digital dalam aktivitas sehari-hari."
            ]
        )

        # Menentukan jumlah rekomendasi berdasarkan skor tema
        if skor == 6:
            jumlah_rekomendasi = 0

        elif skor >= 4:
            jumlah_rekomendasi = 1

        elif skor >= 2:
            jumlah_rekomendasi = 2

        else:
            jumlah_rekomendasi = 3

        # Mengambil rekomendasi sesuai jumlah yang ditentukan
        if jumlah_rekomendasi:
            rekomendasi[tema] = daftar_rekomendasi[:jumlah_rekomendasi]


    return {
        "skor_mentah": skor_mentah,
        "skor_maksimal": skor_maksimal,
        "nilai_akhir": nilai_akhir,
        "skor_tema": hasil_tema,
        "profil": profil,
        "maskot": f"maskot/{gambar}.svg",
        "deskripsi": deskripsi,
        "posisi": posisi,
        "tangga": [item[0] for item in PROFIL[level]],
        "batas": BATAS_NILAI,
        "detail_jawaban": detail_jawaban,
        "rekomendasi": rekomendasi,
        "jumlah_terjawab": len(jawaban_user),
        "jumlah_skenario": len(daftar)
    }