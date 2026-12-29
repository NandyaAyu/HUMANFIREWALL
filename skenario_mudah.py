"""Skenario KUROWALL - Level Mudah (nomor 1-10)."""


def s(id, tema, judul, situasi, pertanyaan, *pilihan):
    """pilihan: (teks, skor, alasan) berurutan A, B, C, D."""
    return {
        "id": id, "tema": tema, "judul": judul,
        "situasi": situasi, "pertanyaan": pertanyaan,
        "pilihan": {h: {"teks": t, "skor": k, "alasan": a}
                    for h, (t, k, a) in zip("ABCD", pilihan)},
    }


SKENARIO_MUDAH = [
s(1, "Penipuan Digital", "Giveaway Dadakan",
"Waduh, rezeki nomplok? Kamu dapat chat dari nomor asing: “Selamat! Kamu menang HP baru dari undian marketplace.” Padahal kamu nggak pernah ikutan undian apa pun. Biar hadiahnya dikirim, kamu diminta menyebutkan kode OTP yang barusan masuk lewat SMS.",
"Gas atau skip, nih?",
("Kasih OTP-nya, tapi minta mereka janji akunmu bakal tetap aman dan nggak diapa-apain", 0, "OTP itu kunci akunmu. Janji orang asing nggak bisa jadi jaminan apa pun."),
("Jangan kasih kode, blokir, lalu laporkan nomornya", 3, "Pas banget! OTP cuma buat kamu. Undian yang nggak pernah kamu ikuti plus minta kode adalah tanda penipuan yang jelas. Memblokir memutus kontak, dan melapor membantu melindungi orang lain."),
("Minta dia kirim foto KTP dan surat resmi pemenang dulu buat memastikan hadiahnya asli", 1, "Foto dan surat gampang banget dipalsukan, dan kamu malah lanjut meladeni."),
("Abaikan saja chatnya tanpa membalas apa pun, lalu lanjut scrolling seperti biasa", 2, "Kamu aman, tapi nomor itu masih bisa menghubungimu dan menipu orang lain.")),

s(2, "Penipuan Digital", "Barang Murah Kebangetan",
"Eits, ada sneakers incaranmu dijual cuma Rp150 ribu, padahal aslinya jutaan! Penjualnya baru bikin akun, fotonya keren, dan katanya stok tinggal satu. Dia minta kamu transfer langsung ke rekening pribadinya, di luar aplikasi belanja, biar “prosesnya cepat”.",
"Kamu pilih apa?",
("Transfer setengahnya dulu sebagai DP, sisanya dibayar setelah barang sampai di rumahmu", 1, "Ruginya lebih kecil, tapi DP-mu tetap bisa raib."),
("Transfer penuh sekarang sebelum kehabisan, lalu simpan bukti transfernya baik-baik", 0, "Bukti transfer nggak bikin uangmu otomatis kembali."),
("Minta video barangnya dengan namamu tertulis di kertas, baru transfer", 2, "Lumayan buat cek barang, tapi pembayaran di luar aplikasi tetap tanpa perlindungan."),
("Batalkan dan cari toko terpercaya dengan pembayaran lewat aplikasi", 3, "Mantap! Harga nggak masuk akal, akun baru, didesak cepat, dan diajak bayar di luar aplikasi adalah paket lengkap tanda bahaya. Sistem pembayaran aplikasi menahan uangmu sampai barang diterima.")),

s(3, "Phishing", "Link Kuota Gratis",
"Nah, di grup keluarga ada yang meneruskan pesan: “KUOTA GRATIS 100GB! Klik sekarang sebelum hangus!” Link-nya aneh, penuh angka dan huruf acak, bukan alamat resmi operator. Tantemu sudah semangat mau ikutan dan minta pendapatmu.",
"Kamu jawab apa?",
("Jangan diklik, cek promonya di aplikasi resmi operator", 3, "Keren! Promo asli bisa dicek di kanal resmi. Alamat acak dan desakan “sebelum hangus” adalah ciri klasik phishing."),
("Klik saja dulu buat lihat isinya, asalkan nanti nggak mengisi data apa pun di sana", 1, "Membuka link mencurigakan saja sudah berisiko."),
("Coba isi pakai nomor HP lama yang sudah jarang dipakai, siapa tahu kuotanya beneran masuk", 0, "Nomor lama bisa masih tersambung ke akun pentingmu."),
("Bilang ke Tante supaya nggak usah ikutan, tanpa perlu membahasnya lagi di grup keluarga", 2, "Tante aman, tapi anggota lain belum tahu bahayanya.")),

s(4, "Phishing", "Akunmu Mau Diblokir!",
"Wah, ada email masuk dengan judul heboh: “Akunmu diblokir dalam 1 jam!” Pengirimnya mengaku dari layanan streaming favoritmu, tapi alamatnya pakai domain gratisan. Di dalamnya ada tombol “Verifikasi Sekarang” yang meminta kata sandi dan nomor kartu.",
"Panik nggak, tuh?",
("Klik tombolnya dan isi kata sandi saja, nomor kartunya dikosongkan supaya uangmu aman", 0, "Kata sandi saja sudah cukup buat membajak akunmu."),
("Balas emailnya dan tanyakan apakah mereka benar dari layanan streaming tersebut", 1, "Penipu pasti mengaku asli, dan balasanmu menandakan emailmu aktif."),
("Buka aplikasi resminya sendiri untuk cek status akun", 3, "Yes! Kamu memeriksa lewat jalur yang kamu percaya, bukan lewat jalur yang disodorkan pengirim. Kalau akunmu memang bermasalah, infonya akan muncul di sana."),
("Hapus emailnya langsung dan anggap masalahnya sudah selesai sampai di situ", 2, "Aman dari jebakan, tapi lebih baik tandai sebagai phishing juga.")),

s(5, "Pelaporan Insiden", "Salah Klik",
"Waduh! Di komputer lab kampus, kamu nggak sengaja klik iklan yang bilang komputernya kena virus. Tiba-tiba muncul banyak jendela aneh dan komputernya jadi lemot. Dosen dan laboran masih ada di ruangan, tapi kamu takut dikira merusak fasilitas.",
"Terus gimana?",
("Tutup semua jendela satu per satu, lalu pakai komputernya lagi kalau sudah normal", 1, "Kelihatan normal belum tentu bersih."),
("Matikan komputer dan pindah ke komputer lain tanpa cerita ke siapa pun", 0, "Pengguna berikutnya bisa ikut kena dan masalahnya nggak tertangani."),
("Berhenti pakai dan langsung bilang ke laboran apa yang terjadi", 3, "Top! Lapor cepat bikin dampaknya kecil. Ceritakan jujur apa yang kamu klik, karena detail itu membantu laboran memeriksa. Salah klik itu manusiawi."),
("Tanya teman sebelah yang jago komputer buat membereskannya diam-diam sebelum kelas selesai", 2, "Niatnya oke, tapi pengelola lab tetap perlu tahu.")),

s(6, "Pelaporan Insiden", "Flashdisk Nyasar",
"Pas lagi nongkrong di koridor kampus, kamu nemu flashdisk tergeletak dengan label “NILAI UAS”. Jiwa kepomu langsung meronta-ronta! Siapa tahu ada bocoran nilai, atau minimal ada petunjuk siapa pemiliknya. Laptopmu juga lagi ada di tas.",
"Apa yang kamu lakukan?",
("Serahkan ke petugas atau bagian IT kampus tanpa membukanya", 3, "Cakep! Flashdisk asing bisa berisi program jahat, dan label menggoda sering dipakai sebagai umpan. Petugas bisa memeriksa dengan aman."),
("Colok ke laptopmu sebentar, cari nama pemiliknya, lalu kembalikan tanpa membuka file nilai", 0, "Sekali colok, laptopmu bisa langsung terinfeksi."),
("Biarkan di tempat semula supaya pemiliknya gampang menemukannya saat balik lagi", 1, "Orang lain bisa mengambil dan mencoloknya."),
("Umumkan di grup angkatan supaya pemiliknya datang dan mengambilnya sendiri darimu", 2, "Membantu, tapi siapa pun bisa mengaku sebagai pemilik.")),

s(7, "Privasi Data", "Boarding Pass Estetik",
"Cieee, yang mau liburan! Kamu sudah di bandara dan pengin banget upload foto boarding pass ke story biar estetik. Di foto itu kelihatan jelas nama lengkap, kode booking, barcode, dan jadwal penerbanganmu. Akunmu juga masih bisa dilihat siapa saja.",
"Jadi, diposting nggak?",
("Posting sekarang, lalu hapus story-nya setelah beberapa menit kalau sudah banyak yang lihat", 1, "Beberapa menit cukup buat orang menyimpan tangkapan layar."),
("Posting seperti biasa karena story juga bakal hilang sendiri dalam 24 jam", 0, "Data yang sudah disalin nggak ikut hilang."),
("Tutup namamu pakai stiker lucu, sisanya biarkan terlihat supaya tetap estetik", 2, "Nama tertutup, tapi kode booking dan barcode masih terbaca."),
("Ganti dengan foto pesawat atau koper tanpa data apa pun", 3, "Vibes liburan dapet, data aman! Kode booking dan barcode bisa dipakai orang lain untuk melihat atau mengubah detail perjalananmu.")),

s(8, "Privasi Data", "Aplikasi Senter Kepo",
"Kamu baru download aplikasi senter karena lucu ada tema kucingnya. Eh, pas dibuka, dia minta akses ke kontak, mikrofon, lokasi, dan galeri. Lah, senter doang kok kepo banget? Padahal HP-mu sebenarnya sudah punya fitur senter bawaan.",
"Kamu bakal gimana?",
("Izinkan semuanya supaya aplikasinya jalan lancar dan tema kucingnya bisa muncul", 0, "Kamu menyerahkan banyak data demi tema lucu."),
("Tolak, hapus aplikasinya, dan pakai senter bawaan HP", 3, "Smart! Izin harus sesuai fungsi. Senter nggak butuh kontak atau mikrofon, jadi aplikasi ini patut dicurigai."),
("Izinkan dulu, nanti izinnya dimatikan lagi kalau kamu sudah selesai mencoba", 1, "Data bisa keburu diambil saat izin aktif."),
("Tolak semua izinnya, tetapi aplikasinya tetap disimpan buat jaga-jaga", 2, "Datamu lebih aman, tapi aplikasi mencurigakan masih nongkrong di HP.")),

s(9, "Password", "Satu Sandi untuk Semua",
"Biar nggak ribet, kamu pakai satu kata sandi yang sama untuk email, media sosial, dan game. Hari ini ada kabar kalau situs game itu kebobolan dan data penggunanya bocor. Kamu belum lihat hal aneh di akun mana pun, sih.",
"Santai atau gerak sekarang?",
("Tunggu saja sampai ada notifikasi login aneh, baru ganti sandi akun yang bermasalah", 0, "Saat notifikasi muncul, bisa jadi sudah terlambat."),
("Ganti sandi akun game saja, karena cuma situs itu yang diberitakan kebobolan", 1, "Email dan media sosialmu masih pakai sandi yang bocor."),
("Ganti semua akun dengan satu sandi baru yang jauh lebih panjang dan rumit", 2, "Lebih baik, tapi satu kebocoran lagi bisa kena semuanya."),
("Buat sandi berbeda tiap akun dan aktifkan 2FA", 3, "Gokil! Sandi unik mencegah efek domino, dan 2FA (verifikasi dua langkah) menambah kunci kedua. Dahulukan email karena dipakai untuk reset akun lain.")),

s(10, "Password", "Sandi Tanggal Lahir",
"Kamu lagi bikin akun baru dan kepikiran pakai sandi nama panggilan plus tanggal lahir, misalnya “Dinda1203”. Gampang diingat, kan? Tapi nama dan ulang tahunmu terpampang jelas di bio media sosial. Kolom sandinya sudah menunggu diisi.",
"Kamu pilih yang mana?",
("Rangkai beberapa kata acak yang panjang dan nggak terkait dirimu", 3, "Sip! Frasa panjang dan acak sulit ditebak tapi masih bisa diingat. Data di bio nggak membantu penebak sama sekali."),
("Tetap pakai “Dinda1203”, tapi tambahkan tanda seru di bagian paling belakang", 1, "Tambahan seperti ini gampang ditebak."),
("Pakai tanggal lahir sahabatmu supaya orang lain nggak bisa mengaitkannya denganmu", 0, "Tetap data pribadi yang bisa dicari, plus milik orang lain."),
("Balik urutannya jadi angka dulu baru nama, lalu pakai huruf kapital di tengahnya", 2, "Sedikit lebih susah, tapi bahan dasarnya masih info publik.")),
]