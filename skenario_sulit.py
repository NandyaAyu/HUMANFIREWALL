"""Skenario KUROWALL - Level Sulit (nomor 21-30)."""
from skenario_mudah import s

T = "Apa langkah yang kamu prioritaskan?"

SKENARIO_SULIT = [
s(21, "Penipuan Digital", "Kas Acara di Ujung Tanduk",
"Kamu bendahara acara. Vendor panggung langganan mengirim chat dari nomor resminya: rekening pembayaran diganti, dan DP harus masuk sore ini atau jadwalmu dilepas ke klien lain. Nada chatnya agak beda, tapi invoice-nya cocok dengan pesanan asli. Nomor itu nggak mengangkat telepon. Ketua mendesakmu transfer karena acara tinggal tiga hari. Kamu punya nomor pemilik vendor dari kontrak lama, tapi dia belum membalas.", T,
("Transfer sebagian ke rekening baru untuk menahan jadwal, sisanya setelah pemilik vendor membalas", 1, "Jadwal belum tentu aman, sementara uang organisasi tetap bisa hilang."),
("Tahan transfer, hubungi pemilik lewat jalur kontrak, datangi kantornya bila perlu, dan siapkan vendor cadangan", 3, "Ini yang paling seimbang. Nomor resmi pun bisa diambil alih, dan invoice asli bisa bocor. Verifikasi lewat jalur terpisah melindungi kas, sedangkan vendor cadangan menjaga acara tetap jalan. Ketua juga perlu diberi tahu risikonya dengan jelas."),
("Transfer penuh ke rekening lama yang tercatat di kontrak, lalu kirim buktinya ke nomor vendor supaya jadwal tetap dikunci", 2, "Uang menuju rekening yang pernah disepakati, tapi rekening bisa saja memang sudah berubah dan jadwal belum pasti."),
("Transfer ke rekening baru karena nomor dan invoice cocok, sambil mencatat persetujuan ketua sebagai pegangan", 0, "Persetujuan ketua membagi tanggung jawab, bukan mengurangi risiko.")),

s(22, "Penipuan Digital", "Sudah Telanjur Transfer",
"Sahabatmu baru sadar “investasi” yang dia ikuti mencurigakan setelah transfer Rp2 juta sejam lalu. Admin bilang uangnya bisa cair kalau dia membayar “pajak” Rp300 ribu dalam 30 menit. Dia malu, ingin menghapus semua chat, dan memohon kamu nggak cerita ke siapa pun. Uang itu sebagian dari biaya kuliahnya. Beberapa teman lain ternyata sedang tertarik ikut.", T,
("Bantu bayar pajaknya sekali saja, karena kalau uang pokok bisa cair, masalah biaya kuliahnya selesai", 0, "Biaya tambahan untuk “mencairkan” adalah pola penipuan lanjutan."),
("Langsung umumkan kronologi dan nama sahabatmu di grup angkatan supaya nggak ada korban berikutnya", 1, "Peringatannya berguna, tapi privasi dan kepercayaannya dikorbankan."),
("Temani dia memblokir admin dan menghapus chat supaya tenang, lalu pelan-pelan cari cara mengganti uangnya", 2, "Kerugian tambahan berhenti, tapi bukti hilang dan peluang pemblokiran dana mengecil."),
("Stop bayar, simpan bukti, hubungi bank dan IASC, lalu ingatkan teman tanpa sebut nama", 3, "Waktu sangat berharga karena rekening tujuan mungkin masih bisa diblokir lewat bank atau Indonesia Anti-Scam Centre. Bukti dibutuhkan untuk laporan. Peringatan anonim melindungi orang lain tanpa mempermalukan korban, dan dia tetap bisa diajak bicara ke keluarga.")),

s(23, "Phishing", "Akun Organisasi Kirim Link",
"Akun Instagram himpunan mendadak mengirim DM berisi link “voting lomba” ke pengikut. Kamu salah satu dari tiga admin. Kamu masih bisa login, tetapi ada perangkat asing. Admin lain bilang mungkin itu HP barunya, namun dia belum yakin. Malam ini pendaftaran acara ditutup dan calon peserta banyak bertanya lewat DM. Sudah ada satu pengikut yang mengaku memasukkan passwordnya di link itu.", T,
("Hapus DM yang terkirim, ganti password, dan jangan umumkan apa pun sebelum jelas siapa pelakunya", 1, "Penerima tetap nggak tahu bahwa link itu bahaya."),
("Tunggu admin lain memastikan perangkatnya, supaya akses acara nggak terputus gara-gara salah duga", 0, "Link terus menyebar selama kamu menunggu."),
("Simpan bukti, amankan akun dan keluarkan semua sesi, peringatkan penerima, lalu alihkan pendaftaran sementara", 3, "Kamu nggak perlu yakin dulu soal pelakunya karena link berbahaya sudah terbukti beredar. Bukti disimpan sebelum berubah, korban diminta segera ganti password, admin dikabari, dan peserta tetap punya jalur daftar."),
("Nonaktifkan akun sementara supaya nggak ada DM baru, lalu urus peringatan dan pemulihannya besok setelah pendaftaran ditutup lewat formulir", 2, "Penyebaran mungkin tertahan, tapi korban terlambat diperingatkan dan peserta kebingungan.")),

s(24, "Phishing", "Undangan Dokumen Dosen",
"Malam sebelum pengumpulan, dosen pembimbing “membagikan” dokumen revisi. Email notifikasinya asli dari layanan cloud, tapi akun pengirimnya alamat pribadi yang belum pernah kamu lihat. Di dalam dokumen ada link untuk membuka “lampiran nilai” yang meminta login ulang. Dosen memang sering bekerja larut dan menjanjikan revisi malam ini. Teman sebimbinganmu bilang sudah login dan aman-aman saja.", T,
("Jangan login, konfirmasi ke dosen lewat kontak yang kamu kenal, peringatkan temanmu, dan lanjutkan draf terakhir", 3, "Notifikasi asli hanya berarti layanannya asli, bukan pengirimnya. Temanmu yang merasa aman tetap perlu segera ganti password. Kamu juga nggak berhenti bekerja selagi menunggu jawaban."),
("Login lewat mode penyamaran supaya password nggak tersimpan, lalu cek revisinya sebelum terlambat", 0, "Mode penyamaran nggak mencegah password terkirim ke pelaku."),
("Laporkan dokumennya sebagai phishing, hapus emailnya, dan kumpulkan versi lamamu tanpa bertanya ke dosen", 1, "Akunmu aman, tapi kalau revisinya asli kamu kehilangan masukan penting dan temanmu belum tertolong."),
("Balas komentar di dokumen itu, tanyakan apakah benar dari dosen, dan tunggu jawabannya sebelum membuka apa pun", 2, "Kamu menahan diri, tapi jawabannya datang dari pemilik dokumen yang justru diragukan.")),

s(25, "Pelaporan Insiden", "Dokumen Kelompok Berubah",
"Sebagian laporan kelompok hilang sehari sebelum deadline. Riwayat menunjukkan perubahan dilakukan akun Sinta, ketua kelompok. Sinta bilang nggak mengubah apa-apa, tetapi pernah login di laptop Bimo. Bimo sedang bersitegang dengan anggota lain dan belum bisa dihubungi. Versi lama masih tersedia, dan tiga anggota harus tetap menulis malam ini. Ada yang mengusulkan screenshot riwayatnya disebar ke grup kelas.", T,
("Pulihkan versi lama sekarang juga dan lanjut bekerja, urusan siapa pelakunya dibahas setelah deadline", 1, "Pekerjaan jalan, tapi akses yang sama masih terbuka dan bisa berulang."),
("Kunci dokumen untuk semua orang sampai Bimo menjelaskan, supaya bukti nggak berubah sedikit pun", 0, "Kelompok berhenti total dan akun Sinta tetap belum aman."),
("Keluarkan Bimo dari dokumen, pulihkan versi lama, lalu laporkan dia ke dosen disertai riwayat perubahannya", 2, "Akses dibatasi, tapi riwayat hanya menunjukkan akun, belum membuktikan orangnya."),
("Simpan bukti, amankan akun Sinta, pulihkan di salinan kerja, atur akses, dan sampaikan fakta ke dosen", 3, "Kamu menjaga bukti, menutup celah, dan tugas tetap berjalan. Melapor berdasarkan fakta tanpa menuduh melindungi Bimo kalau ternyata bukan dia. Screenshot cukup untuk pihak yang berwenang, bukan disebar.")),

s(26, "Pelaporan Insiden", "Server Proyek Aneh",
"Website proyekmu dipakai puluhan mahasiswa untuk mendaftar. Malam ini muncul akun admin yang nggak kamu kenal. Kamu belum tahu apakah itu buatan anggota tim atau penyusup. Demo ke dosen besok pagi, ketua tim sulit dihubungi, dan database berisi nomor HP. Kamu punya akses mematikan pendaftaran, mencadangkan data, serta menghapus akun.", T,
("Hapus akun asing itu dan ganti password adminmu, lalu biarkan website tetap berjalan untuk demo", 1, "Jejak bisa hilang dan pintu masuk lain mungkin masih ada."),
("Simpan log, batasi akses publik, nonaktifkan akun itu, dan laporkan ke dosen serta tim", 3, "Menonaktifkan bisa dibatalkan, menghapus belum tentu. Data pendaftar terlindungi, bukti tersimpan, dan dosen bisa memutuskan soal demo. Untuk besok, siapkan versi lokal berisi data contoh."),
("Matikan server dan hapus databasenya supaya nomor HP pendaftar nggak mungkin diambil lagi", 0, "Bukti dan data musnah, padahal kalau sudah dicuri, menghapus nggak menariknya kembali."),
("Pantau log semalaman tanpa mengubah apa pun, supaya pelakunya ketahuan dan demo nggak terganggu", 2, "Bisa dapat petunjuk, tapi data pendaftar dibiarkan terpapar.")),

s(27, "Privasi Data", "Data Teman Tersebar",
"Di grup angkatan, seseorang mengunggah spreadsheet berisi alamat dan nomor orang tua mahasiswa. Sebagian datanya benar. Temanmu panik karena mulai menerima telepon asing. Kamu bukan admin, sumber bocornya belum diketahui, dan beberapa orang meneruskan file itu “buat ngecek nama sendiri”. Kampus sedang libur, tapi punya kanal pengaduan online.", T,
("Minta admin menghapus, simpan bukti seperlunya, lapor kampus, dan bantu teman mengamankan diri", 3, "Prioritasnya menghentikan penyebaran sambil menjaga bukti secukupnya: waktu, pengunggah, dan tangkapan layar yang datanya ditutup. Libur bukan alasan menunda karena ada kanal online. Temanmu juga perlu waspada telepon penipuan."),
("Unduh filenya lalu kirim ke setiap orang yang tercantum, supaya mereka tahu data apa saja yang bocor", 0, "Data semua orang malah tersebar lebih jauh."),
("Cari tahu dulu siapa pembuat file aslinya dengan bertanya di grup, baru lapor setelah punya nama", 1, "Investigasi amatir memperlambat penanganan dan bisa salah tuduh."),
("Kirim peringatan tegas di grup agar semua berhenti meneruskan file, lalu tunggu kampus masuk untuk melapor langsung", 2, "Peringatan membantu, tapi file masih ada dan laporan tertunda.")),

s(28, "Privasi Data", "Pelacakan Demi Keselamatan?",
"Temanmu nggak pulang sejak sore dan belum membalas chat. Keluarganya cemas. Kamu masih menyimpan akses akun lokasinya karena dulu membantu mencari HP hilang, tanpa izin untuk memakainya lagi. Dia pernah bilang ingin menyendiri setelah bertengkar, tapi juga punya kondisi kesehatan yang membutuhkan obat malam. Ada kontak darurat, teman dekat, dan petugas yang bisa dihubungi.", T,
("Buka lokasinya diam-diam, cek sebentar, lalu jangan beri tahu siapa pun kalau ternyata dia baik-baik saja", 0, "Akses lama bukan izin baru, apalagi dirahasiakan."),
("Tunggu sampai besok pagi demi menghargai keinginannya menyendiri, sambil sesekali mengirim chat", 1, "Risiko obat yang terlewat membuat menunggu terlalu berbahaya."),
("Hubungi keluarga, teman dekat, dan petugas sekarang, sampaikan soal obat dan akses lokasi yang kamu punya", 3, "Keselamatan didahulukan lewat orang yang tepat. Kamu jujur soal akses itu sehingga keputusan memakainya diambil bersama pihak berwenang atau keluarga, bukan diam-diam sendirian. Setelah aman, cabut aksesmu."),
("Buka lokasinya bersama keluarga, bagikan hanya kepada mereka, dan hapus aksesmu setelah temanmu ditemukan", 2, "Bisa masuk akal saat nyawa terancam, tapi jalur darurat sebaiknya dilibatkan dulu atau bersamaan.")),

s(29, "Password", "Admin Tunggal Menghilang",
"Akun email himpunan menyimpan proposal dan akses pendaftaran. Passwordnya cuma diketahui mantan ketua yang sulit dihubungi. Sponsor menunggu balasan hari ini. Seorang anggota menemukan password lama di chat dan menawarkan mencobanya. Nomor pemulihan ternyata masih milik mantan ketua, sementara pembina organisasi bisa memberi surat resmi dan punya kontak alternatifnya.", T,
("Coba password lama itu sekali saja, kalau berhasil langsung ganti nomor pemulihannya dengan milikmu", 1, "Kamu belum punya kewenangan jelas, dan akun kembali bergantung pada satu orang."),
("Minta pembina menghubungi mantan ketua untuk serah terima resmi, dan balas sponsor lewat email sementara", 3, "Akses dipulihkan secara sah dan sponsor tetap dilayani. Setelah berhasil, pakai password manager bersama, 2FA, dan minimal dua penanggung jawab supaya kejadian ini nggak terulang."),
("Buat email himpunan baru dan pindahkan semua urusan ke sana, akun lama dibiarkan saja", 2, "Kerja bisa jalan, tapi proposal dan akses lama tetap tertinggal tanpa pengelola."),
("Minta teman yang jago IT membobol akunnya karena akun itu memang milik organisasi, bukan pribadi", 0, "Membobol akses nggak bisa dibenarkan hanya karena tujuannya baik.")),

s(30, "Password", "Password Bocor Saat Presentasi",
"Saat presentasi online, password akun server kelompok nggak sengaja tampil beberapa detik. Sesinya direkam dan dihadiri orang luar. Server sedang dipakai demo, password itu juga tertanam di aplikasi, jadi menggantinya sembarangan bisa bikin layanan mati. Presentasimu selesai lima menit lagi. Rekan yang paham konfigurasi ada di ruangan dan bisa membantu.", T,
("Berhenti membagikan layar, minta rekan segera mengganti dan memperbarui aplikasi, lalu cek log", 3, "Password yang sudah tampil harus dianggap bocor. Dengan rekan yang paham, gangguan bisa singkat. Jelaskan jeda ke audiens, tahan rekaman, dan periksa apakah ada login asing."),
("Lanjutkan presentasi sampai selesai, lalu ganti password dan edit rekamannya setelah semua orang keluar", 2, "Demo aman, tapi ada jeda lima menit yang bisa dimanfaatkan peserta."),
("Minta panitia menghapus rekaman dan mengingatkan peserta supaya nggak memakai password yang mereka lihat", 0, "Orang yang sudah mencatatnya tetap bisa masuk."),
("Ganti password langsung dari panel server saat itu juga tanpa memberi tahu rekan atau mengubah aplikasi", 1, "Akses bocor tertutup cepat, tapi layanan bisa mati dan tim kebingungan.")),
]