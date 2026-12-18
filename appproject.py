from flask import Flask, render_template, request, redirect, url_for, session

from scenario1 import SCENARIOS
from penilaianproject import (
    get_feedback_skenario,
    hitung_skor_mentah,
    generate_result
)
from logger_project import logger

app = Flask(__name__)

# Kunci untuk mengelola session Flask
app.secret_key = "MINIPBLHEBATPBLKERENFIREWALLYMENANGAWARDS"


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

    nama = request.form.get("nama", "").strip()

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

    return redirect(url_for("skenario"))


# ==========================================
# 3. MENAMPILKAN SKENARIO
# ==========================================

@app.route("/skenario")
def skenario():

    jawaban_user = session.get("jawaban", {})

    nomor = session.get("nomor", 0)

    # Memeriksa apakah semua skenario sudah selesai
    if nomor >= len(SCENARIOS):
        return redirect(url_for("hasil"))

    data_skenario = SCENARIOS[nomor]

    skor_mentah = hitung_skor_mentah(jawaban_user)

    return render_template(
        "index.html",
        halaman="skenario",
        nama=session.get("nama"),
        skenario=data_skenario,
        nomor=nomor + 1,
        total=len(SCENARIOS),
        skor_mentah=skor_mentah
    )


# ==========================================
# 4. MEMPROSES JAWABAN
# ==========================================

@app.route("/jawab", methods=["POST"])
def jawab():

    jawaban = request.form.get("jawaban")

    nomor = session.get("nomor", 0)

    if nomor >= len(SCENARIOS):
        return redirect(url_for("hasil"))

    if jawaban not in ["A", "B", "C", "D"]:
        return redirect(url_for("skenario"))

    id_skenario = SCENARIOS[nomor]["id"]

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
        total=len(SCENARIOS)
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

    jawaban_user = session.get("jawaban", {})

    # Hasil hanya boleh ditampilkan jika semua skenario dijawab
    if len(jawaban_user) != len(SCENARIOS):
        return redirect(url_for("skenario"))

    hasil_penilaian = generate_result(jawaban_user)

    logger.info(
            f"HASIL | nama={session.get('nama')} | nilai={hasil_penilaian['nilai_akhir']} "
            f"| profil={hasil_penilaian['profil']}"
    )

    return render_template(
        "index.html",
        halaman="profil",
        nama=session.get("nama"),
        hasil=hasil_penilaian
    )


# ==========================================
# 7. MENAMPILKAN REKOMENDASI PERSONAL
# ==========================================

@app.route("/rekomendasi")
def rekomendasi():

    jawaban_user = session.get("jawaban", {})

    # Memastikan semua skenario sudah dijawab
    if len(jawaban_user) != len(SCENARIOS):
        return redirect(url_for("skenario"))

    hasil_penilaian = generate_result(jawaban_user)

    

    return render_template(
        "index.html",
        halaman="rekomendasi",
        nama=session.get("nama"),
        hasil=hasil_penilaian
    )


# ==========================================
# 8. MENJALANKAN APLIKASI
# ==========================================

if __name__ == "__main__":
    app.run(debug=True)