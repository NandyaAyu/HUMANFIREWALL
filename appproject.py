import os
import secrets

from flask import Flask, render_template, request, redirect, url_for, session

from penilaianproject import (
    get_feedback_skenario,
    hitung_skor_mentah,
    generate_result,
    LEVEL
)
from logger_project import logger

app = Flask(__name__)

# Kunci untuk mengelola session Flask
# Saat online, isi environment variable SECRET_KEY
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)


# ==========================================
# 0. HALAMAN PEMBUKA (SPLASH) - BARU
# ==========================================

@app.route("/")
def index():
    # Halaman pertama: logo FIREWALLY dengan animasi,
    # lalu otomatis pindah ke halaman beranda.
    return render_template("index.html", halaman="splash")


# ==========================================
# 1. HALAMAN AWAL (BERANDA)
# ==========================================

@app.route("/beranda")
def beranda():
    return render_template("index.html", halaman="beranda")


# ==========================================
# 2. MEMULAI PERMAINAN
# ==========================================

@app.route("/mulai", methods=["POST"])
def mulai():

    nama = " ".join(request.form.get("nama", "").replace("|", " ").split())[:30]

    if not any(huruf.isalpha() for huruf in nama):
        return render_template(
            "index.html",
            halaman="beranda",
            error="Nama harus mengandung minimal satu huruf."
        )

    session.clear()

    session["nama"] = nama
    session["jawaban"] = {}
    session["nomor"] = 0
    logger.info(f"MULAI | nama={nama}")

    return redirect(url_for("pilih_level"))


# ==========================================
# 2B. MEMILIH LEVEL
# ==========================================

@app.route("/level", methods=["GET", "POST"])
def pilih_level():

    if "nama" not in session:
        return redirect(url_for("beranda"))

    level = request.form.get("level")

    if request.method == "POST" and level in LEVEL:
        session["level"] = level
        session["jawaban"] = {}
        session["nomor"] = 0
        logger.info(f"LEVEL | nama={session['nama']} | level={level}")
        return redirect(url_for("skenario"))

    return render_template(
        "index.html",
        halaman="level",
        nama=session["nama"],
        daftar_level=LEVEL
    )


def daftar_aktif():
    """Skenario sesuai level di session (None jika belum memilih)."""
    level = session.get("level")
    return LEVEL[level]["skenario"] if level in LEVEL else None


def sudah_selesai(daftar):
    return set(session.get("jawaban", {})) == {str(s["id"]) for s in daftar}


# ==========================================
# 3. MENAMPILKAN SKENARIO
# ==========================================

@app.route("/skenario")
def skenario():

    daftar = daftar_aktif()
    if daftar is None:
        return redirect(url_for("pilih_level"))

    jawaban_user = session.get("jawaban", {})

    nomor = session.get("nomor", 0)

    # Memeriksa apakah semua skenario sudah selesai
    if nomor >= len(daftar):
        return redirect(url_for("hasil"))

    data_skenario = daftar[nomor]

    skor_mentah = hitung_skor_mentah(jawaban_user)

    return render_template(
        "index.html",
        halaman="skenario",
        nama=session.get("nama"),
        skenario=data_skenario,
        nomor=nomor + 1,
        total=len(daftar),
        skor_mentah=skor_mentah
    )


# ==========================================
# 4. MEMPROSES JAWABAN
# ==========================================

@app.route("/jawab", methods=["POST"])
def jawab():

    daftar = daftar_aktif()
    if daftar is None:
        return redirect(url_for("pilih_level"))

    jawaban = request.form.get("jawaban")

    nomor = session.get("nomor", 0)

    if nomor >= len(daftar):
        return redirect(url_for("hasil"))

    if jawaban not in ["A", "B", "C", "D"]:
        return redirect(url_for("skenario"))

    id_skenario = daftar[nomor]["id"]

    # Tolak jawaban untuk soal lain (refresh, tombol back, level lain)
    if request.form.get("id_skenario") != str(id_skenario):
        return redirect(url_for("skenario"))

    jawaban_user = session.get("jawaban", {})

    # Menyimpan jawaban pengguna
    jawaban_user[str(id_skenario)] = jawaban

    session["jawaban"] = jawaban_user

    # Mengambil skor dan alasan jawaban
    feedback = get_feedback_skenario(
        id_skenario,
        jawaban
    )
    logger.info(
        f"JAWAB | nama={session.get('nama')} | skenario={id_skenario} "
        f"| pilihan={jawaban} | skor={feedback['skor']}"
    )

    # Menghitung skor mentah terbaru
    skor_mentah = hitung_skor_mentah(jawaban_user)

    # Menyiapkan nomor skenario berikutnya
    session["nomor"] = nomor + 1

    return render_template(
        "index.html",
        halaman="feedback",
        nama=session.get("nama"),
        feedback=feedback,
        skor_mentah=skor_mentah,
        nomor=nomor + 1,
        total=len(daftar)
    )


# ==========================================
# 5. MELANJUTKAN KE SKENARIO BERIKUTNYA
# ==========================================

@app.route("/lanjut")
def lanjut():

    return redirect(url_for("skenario"))


# ==========================================
# 6. MENAMPILKAN HUMAN FIREWALL PROFILE
# ==========================================

@app.route("/hasil")
def hasil():

    daftar = daftar_aktif()
    if daftar is None:
        return redirect(url_for("pilih_level"))
    if not sudah_selesai(daftar):
        return redirect(url_for("skenario"))

    jawaban_user = session.get("jawaban", {})

    hasil_penilaian = generate_result(jawaban_user, session["level"])

    logger.info(
            f"HASIL | nama={session.get('nama')} | level={session['level']} | nilai={hasil_penilaian['nilai_akhir']} "
            f"| profil={hasil_penilaian['profil']}"
    )

    return render_template(
        "index.html",
        halaman="profil",
        level=LEVEL[session["level"]]["nama"],
        nama=session.get("nama"),
        hasil=hasil_penilaian
    )


# ==========================================
# 7. MENAMPILKAN REKOMENDASI PERSONAL
# ==========================================

@app.route("/rekomendasi")
def rekomendasi():

    daftar = daftar_aktif()
    if daftar is None:
        return redirect(url_for("pilih_level"))
    if not sudah_selesai(daftar):
        return redirect(url_for("skenario"))

    jawaban_user = session.get("jawaban", {})

    hasil_penilaian = generate_result(jawaban_user, session["level"])

    

    return render_template(
        "index.html",
        halaman="rekomendasi",
        nama=session.get("nama"),
        hasil=hasil_penilaian
    )


# ==========================================
# 7B. HALAMAN FEEDBACK PENGGUNA
# ==========================================

def bersihkan(teks, batas):
    """Jadikan satu baris, buang pemisah log, lalu batasi panjang."""
    return " ".join(teks.replace("|", " ").split())[:batas]


@app.route("/ulasan", methods=["GET", "POST"])
def ulasan():

    error = None
    saran = ""

    if request.method == "POST":
        rating = request.form.get("rating")
        saran = request.form.get("saran", "")[:500]

        if rating in ["puas", "tidak puas"]:
            logger.info(
                f"FEEDBACK | nama={session.get('nama', 'Tamu')} "
                f"| level={session.get('level', '-')} | rating={rating} "
                f"| saran={bersihkan(saran, 500)}"
            )
            return redirect(url_for("ulasan", terkirim=1))

        error = "Pilih dulu Wally puas atau tidak puas."

    return render_template(
        "index.html",
        halaman="ulasan",
        terkirim=request.args.get("terkirim"),
        error=error,
        saran=saran
    )


# ==========================================
# 8. MENJALANKAN APLIKASI
# ==========================================

if __name__ == "__main__":
    app.run(debug=True)