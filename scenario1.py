
SCENARIOS = [
    {
        'id': 1,
        'tema': 'Scam',
        'judul': 'Hadiah Rp5.000.000 Mengatasnamakan Baim Wong',
        'situasi': (
            'Kamu lagi santai, tiba-tiba ada SMS dari seseorang yang mengaku '
            'sebagai Baim Wong. Katanya, kamu memenangkan hadiah Rp5.000.000! '
            'Wah, siapa yang nggak tertarik, coba?\n\n'
            'Tapi tunggu dulu! Untuk mengambil hadiah tersebut, kamu diminta '
            'mengeklik sebuah tautan dan memasukkan nama lengkap, nomor rekening, '
            'PIN, serta kode OTP. Setelah diperiksa, ternyata tautan itu mengarah '
            'ke situs palsu yang tampilannya mirip situs resmi.'
        ),
        'pertanyaan': 'Apa tindakan paling tepat yang akan kamu lakukan?',
        'pilihan': {
            'A': {
                'teks': 'Klik tautannya dan isi semua data yang diminta supaya hadiahnya bisa langsung diterima.',
                'skor': 0,
                'alasan': (
                    'Waduh, jangan sampai tergiur dulu! Data pribadi, PIN, dan OTP '
                    'kamu bisa dicuri dan disalahgunakan untuk mengambil alih akun '
                    'atau mengakses rekening. Hadiah besar belum tentu benar-benar ada!'
                )
            },
            'B': {
                'teks': 'Buka tautannya dan isi data yang menurutmu nggak terlalu penting.',
                'skor': 1,
                'alasan': (
                    'Eits, data yang kelihatannya sepele juga bisa disalahgunakan, lho. '
                    'Selain itu, tautan tersebut bisa mengarah ke situs berbahaya. '
                    'Jadi, jangan asal mengisi data di situs yang belum jelas!'
                )
            },
            'C': {
                'teks': 'Jangan buka tautan, jangan berikan data pribadi, dan cek informasi hadiah melalui sumber resmi.',
                'skor': 3,
                'alasan': (
                    'Nah, ini baru pilihan paling aman! Kamu nggak gampang tergiur '
                    'dan memilih memastikan informasi melalui sumber resmi. '
                    'Ingat, jangan sampai hadiah yang belum tentu nyata malah '
                    'membuat data pribadimu terancam.'
                )
            },
            'D': {
                'teks': 'Balas SMS dan minta bukti hadiah sebelum mengisi data.',
                'skor': 2,
                'alasan': (
                    'Niatnya ingin memastikan dulu, sih. Tapi, meminta bukti belum '
                    'tentu menjamin hadiahnya asli karena penipu juga bisa membuat '
                    'bukti palsu. Membalas pesan juga bisa memberi tahu pelaku '
                    'bahwa nomormu aktif.'
                )
            }
        }
    },
    {
        'id': 2,
        'tema': 'Phishing',
        'judul': 'Kartu ATM Tertelan dan Nomor Layanan Bantuan',
        'situasi': (
            'Kamu lagi mengambil uang di ATM, eh tiba-tiba kartu ATM tertelan '
            'mesin. Panik? Wajar banget! Kamu lalu melihat stiker nomor layanan '
            'bantuan yang terpasang di mesin ATM dan langsung menghubungi nomor itu.\n\n'
            'Orang yang menjawab mengaku sebagai petugas bank. Katanya, dia bisa '
            'membantu proses pemblokiran kartu. Tapi, dia malah meminta nomor '
            'rekening, PIN ATM, dan kode OTP milikmu.\n\n'
            'Karena sedang panik, kamu mulai berpikir bahwa orang tersebut '
            'memang benar-benar petugas bank.'
        ),
        'pertanyaan': 'Apa tindakan paling tepat dalam situasi tersebut?',
        'pilihan': {
            'A': {
                'teks': 'Memberikan data yang diminta karena petugas mengatakan data tersebut diperlukan untuk memblokir kartu.',
                'skor': 0,
                'alasan': (
                    'Jangan asal percaya! PIN dan OTP itu rahasia. Kalau sampai '
                    'diberikan kepada orang yang salah, data tersebut bisa '
                    'disalahgunakan untuk mengakses rekening atau melakukan '
                    'transaksi tanpa izin.'
                )
            },
            'B': {
                'teks': 'Memberikan nomor rekening terlebih dahulu, lalu menanyakan alasan petugas membutuhkan PIN dan OTP.',
                'skor': 2,
                'alasan': (
                    'Bertanya memang langkah yang baik, tetapi belum membuktikan '
                    'bahwa penelepon tersebut benar-benar petugas bank. Ingat, '
                    'jangan pernah memberikan PIN atau OTP kepada siapa pun!'
                )
            },
            'C': {
                'teks': 'Meminta petugas menjelaskan prosedur pemblokiran kartu, lalu mengikuti instruksinya selama terdengar masuk akal.',
                'skor': 1,
                'alasan': (
                    'Hati-hati, ya! Penipu juga bisa memberikan penjelasan yang '
                    'terdengar meyakinkan supaya kamu percaya. Jangan hanya '
                    'mengandalkan perkataan seseorang untuk memastikan identitasnya.'
                )
            },
            'D': {
                'teks': 'Menghubungi bank melalui nomor atau kanal resmi dari sumber terpercaya tanpa memberikan PIN atau OTP.',
                'skor': 3,
                'alasan': (
                    'Nah, ini pilihan paling aman! Hubungi bank melalui kanal '
                    'resmi yang kamu temukan sendiri. Dengan begitu, kamu bisa '
                    'memastikan masalahnya tanpa mempertaruhkan data rahasia. '
                    'PIN dan OTP bukan untuk dibagikan kepada orang lain!'
                )
            }
        }
    },
    {
        'id': 3,
        'tema': 'Phishing',
        'judul': 'Permintaan Login Ulang pada Portal Kampus',
        'situasi': (
            'Kamu lagi sibuk mengerjakan tugas kuliah, tiba-tiba masuk email yang '
            'mengaku berasal dari bagian administrasi kampus. Katanya, sistem '
            'akademik sedang diperbarui dan semua mahasiswa diminta login ulang '
            'agar akun tetap aktif.\n\n'
            'Email tersebut menampilkan logo kampus dan menyertakan tautan menuju '
            'halaman login. Tampilannya bahkan mirip banget dengan portal kampus '
            'yang biasa kamu gunakan.\n\n'
            'Setelah membuka tautan, muncul halaman yang meminta alamat email '
            'dan password. Kamu mulai berpikir untuk memasukkan data login '
            'agar akun tetap aktif.'
        ),
        'pertanyaan': 'Apa yang akan kamu lakukan?',
        'pilihan': {
            'A': {
                'teks': 'Langsung memasukkan email dan password karena halaman login terlihat sama seperti portal kampus.',
                'skor': 0,
                'alasan': (
                    'Waduh, jangan buru-buru percaya! Tampilan situs bisa ditiru '
                    'oleh penipu supaya terlihat seperti portal asli. Kalau '
                    'kamu memasukkan data login, email dan password bisa dicuri.'
                )
            },
            'B': {
                'teks': 'Tidak langsung login. Kamu memeriksa informasi pembaruan melalui kanal resmi kampus, tetapi belum mengonfirmasi langsung kepada pihak kampus.',
                'skor': 2,
                'alasan': (
                    'Bagus! Kamu sudah nggak langsung memasukkan data login. '
                    'Tapi, akan lebih baik jika kamu juga mengonfirmasi informasi '
                    'tersebut kepada pihak kampus melalui jalur resmi yang '
                    'terpisah dari email tadi.'
                )
            },
            'C': {
                'teks': 'Tidak memasukkan data login dan mengonfirmasi informasi pembaruan melalui pihak kampus atau kanal akademik resmi.',
                'skor': 3,
                'alasan': (
                    'Mantap! Kamu nggak gampang terpancing untuk login. Kamu '
                    'memilih memastikan informasi melalui sumber terpercaya '
                    'sebelum mengambil tindakan. Sikap seperti ini bisa '
                    'membantumu terhindar dari phishing!'
                )
            },
            'D': {
                'teks': 'Membalas email untuk menanyakan apakah mahasiswa memang wajib login ulang.',
                'skor': 1,
                'alasan': (
                    'Kelihatannya masuk akal, tetapi belum tentu aman. Penipu '
                    'bisa saja membalas email dengan berpura-pura sebagai pihak '
                    'kampus. Lebih baik konfirmasi melalui kanal resmi yang '
                    'terpisah dari email tersebut.'
                )
            }
        }
    },
    {
        'id': 4,
        'tema': 'Scam',
        'judul': 'Undangan Nikah dari Nomor Baru',
        'situasi': (
            'Kamu lagi rebahan sambil main HP setelah pulang kuliah atau kerja. '
            'Tiba-tiba ada chat WhatsApp dari nomor yang nggak ada di kontakmu. '
            'Foto profilnya juga kosong.\n\n'
            '"Haii, aku Dina, teman SMA kamu dulu. Aku ganti nomor. Btw, aku mau '
            'nikah bulan depan. Ini undangannya, wajib datang ya!"\n\n'
            'Di bawah pesan tersebut ada file bernama "Undangan_Nikah_Dina.apk". '
            'Kamu memang punya teman SMA bernama Dina, tetapi sudah lama nggak '
            'kontakan dengannya.'
        ),
        'pertanyaan': 'Apa yang akan kamu lakukan?',
        'pilihan': {
            'A': {
                'teks': 'Langsung klik dan instal karena penasaran Dina menikah dengan siapa.',
                'skor': 0,
                'alasan': (
                    'Waduh, jangan sampai rasa penasaran bikin kamu ceroboh! '
                    'File dengan ekstensi .apk merupakan file aplikasi Android, '
                    'bukan gambar undangan biasa. Jika aplikasi tersebut '
                    'berbahaya dan kamu menginstalnya serta memberikan izin '
                    'tertentu, data atau fungsi perangkatmu bisa disalahgunakan.'
                )
            },
            'B': {
                'teks': 'Nggak membuka file tersebut. Kamu menghubungi Dina lewat nomor lamanya atau bertanya kepada teman yang masih mengenalnya.',
                'skor': 3,
                'alasan': (
                    'Nah, ini pilihan paling tepat! Kamu nggak mengambil risiko '
                    'dengan membuka file mencurigakan dan memilih memastikan '
                    'identitas pengirim lewat jalur komunikasi yang sudah dikenal. '
                    'Lebih baik memastikan dulu daripada menyesal kemudian!'
                )
            },
            'C': {
                'teks': 'Membalas chat dan bertanya, "Eh, ini benar-benar Dina? Kok tiba-tiba ganti nomor?"',
                'skor': 1,
                'alasan': (
                    'Kamu memang belum menginstal apa pun, tetapi membalas pesan '
                    'belum memastikan identitas pengirim. Penipu bisa saja '
                    'memberikan jawaban yang meyakinkan supaya kamu percaya '
                    'dan akhirnya membuka file tersebut.'
                )
            },
            'D': {
                'teks': 'Nggak membuka file dan membiarkan pesan tersebut tanpa membalas.',
                'skor': 2,
                'alasan': (
                    'Cukup aman karena kamu nggak membuka file mencurigakan. '
                    'Tapi, kalau akun temanmu memang disalahgunakan, kamu bisa '
                    'memberitahunya lewat jalur komunikasi lain yang lebih terpercaya.'
                )
            }
        }
    },
    {
        'id': 5,
        'tema': 'Phishing',
        'judul': 'Telepon dari "Customer Service Bank"',
        'situasi': (
            'Kamu lagi menunggu ojol di pinggir jalan ketika HP tiba-tiba berdering. '
            'Nomornya nggak dikenal, tetapi akhirnya kamu angkat.\n\n'
            '"Selamat sore, Kak. Saya dari Customer Service Bank [nama bank]. '
            'Mohon maaf mengganggu. Kami mendeteksi transaksi sebesar Rp15 juta '
            'dari rekening Kakak ke luar kota. Kalau bukan Kakak yang melakukan '
            'transfer, kami bisa membantu membatalkannya. Kami baru saja mengirim '
            'kode ke SMS Kakak. Mohon dibacakan karena waktunya terbatas."\n\n'
            'Kamu langsung mengecek HP dan ternyata benar ada SMS masuk berisi '
            'enam digit angka. Duh, mulai panik, nih!'
        ),
        'pertanyaan': 'Apa tindakan paling tepat dalam situasi tersebut?',
        'pilihan': {
            'A': {
                'teks': 'Matikan telepon, abaikan, lalu lanjut menunggu ojol.',
                'skor': 2,
                'alasan': (
                    'Bagus, kamu nggak memberikan kode OTP kepada penelepon. '
                    'Namun, karena ada kode verifikasi yang masuk tanpa kamu '
                    'minta, sebaiknya tetap periksa keamanan rekening melalui '
                    'kanal resmi bank.'
                )
            },
            'B': {
                'teks': 'Tutup telepon tanpa memberikan kode apa pun, lalu periksa rekening melalui aplikasi atau nomor call center resmi bank.',
                'skor': 3,
                'alasan': (
                    'Nah, ini baru langkah yang tepat! Kamu nggak memberikan '
                    'OTP, memutus kontak, dan memeriksa rekening lewat jalur '
                    'resmi yang kamu cari sendiri. Jangan pernah memberikan '
                    'OTP, PIN, atau password kepada penelepon!'
                )
            },
            'C': {
                'teks': 'Bacakan kodenya karena takut uang Rp15 juta hilang.',
                'skor': 0,
                'alasan': (
                    'Jangan sampai panik membuatmu memberikan kode rahasia! '
                    'OTP digunakan untuk memverifikasi akses atau transaksi. '
                    'Penipu sering membuat korban terburu-buru supaya kode '
                    'tersebut langsung diberikan.'
                )
            },
            'D': {
                'teks': 'Minta penelepon menyebutkan nama lengkap dan nomor rekeningmu terlebih dahulu sebelum memberikan kode.',
                'skor': 1,
                'alasan': (
                    'Kedengarannya seperti cara untuk memastikan identitas, '
                    'tetapi belum tentu aman. Nama dan informasi dasar seseorang '
                    'bisa saja diketahui orang lain. Itu bukan bukti bahwa '
                    'penelepon benar-benar petugas bank. OTP tetap harus dirahasiakan!'
                )
            }
        }
    },
    {
        'id': 6,
        'tema': 'Scam',
        'judul': 'Kerja Sampingan "Cuma Like dan Subscribe"',
        'situasi': (
            'Akhir bulan, uangmu mulai menipis. Tiba-tiba ada chat dari nomor asing:\n\n'
            '"Halo, Kak! Ada kerja part-time dari rumah. Tugasnya cuma like video '
            'dan follow akun. Penghasilan bisa mencapai Rp300.000–Rp800.000 per hari. '
            'Gampang, nggak perlu pengalaman, dan bisa untuk mahasiswa maupun pelajar."\n\n'
            'Awalnya kamu ragu, tetapi akhirnya mencoba. Eh, ternyata kamu benar-benar '
            'dibayar Rp50.000 untuk tugas pertama! Kamu kemudian dimasukkan ke grup '
            'Telegram yang berisi puluhan orang.\n\n'
            'Admin menawarkan "tugas premium" dengan meminta deposit Rp500.000 '
            'dan menjanjikan uang kembali sebesar Rp700.000. Beberapa anggota grup '
            'juga menunjukkan bukti transfer dan mengaku sudah mendapatkan keuntungan.'
        ),
        'pertanyaan': 'Apa tindakan paling tepat dalam situasi tersebut?',
        'pilihan': {
            'A': {
                'teks': 'Transfer Rp500.000 karena tugas pertama sudah terbukti dibayar dan banyak anggota grup mengaku mendapat keuntungan.',
                'skor': 0,
                'alasan': (
                    'Hati-hati, ini punya ciri-ciri task scam! Pembayaran kecil '
                    'di awal bisa digunakan untuk membangun kepercayaan. Bukti '
                    'transfer di grup juga belum tentu asli. Jangan mengirim '
                    'uang hanya untuk mendapatkan pekerjaan atau keuntungan '
                    'yang belum jelas.'
                )
            },
            'B': {
                'teks': 'Keluar dari grup dan mengabaikan tawaran tersebut.',
                'skor': 2,
                'alasan': (
                    'Bagus! Kamu berhasil menghindari risiko kehilangan uang. '
                    'Namun, kamu juga bisa melaporkan akun atau grup tersebut '
                    'agar pihak platform dapat meninjaunya.'
                )
            },
            'C': {
                'teks': 'Mencoba transfer Rp100.000 terlebih dahulu untuk menguji apakah tugas premium benar-benar membayar.',
                'skor': 1,
                'alasan': (
                    'Walaupun nominalnya lebih kecil, uang tersebut tetap '
                    'berisiko hilang. Penipu bisa menggunakan pembayaran kecil '
                    'sebagai alasan untuk meminta deposit yang lebih besar. '
                    'Jangan sampai terjebak dengan alasan "tanggung sedikit lagi"!'
                )
            },
            'D': {
                'teks': 'Berhenti, nggak mengirim uang, keluar dari grup, menyimpan bukti percakapan, lalu melaporkan akun tersebut melalui kanal resmi.',
                'skor': 3,
                'alasan': (
                    'Keren! Kamu berhasil menghindari kerugian sekaligus '
                    'menyimpan bukti yang mungkin diperlukan saat pelaporan. '
                    'Dengan melaporkan akun tersebut, kamu juga membantu '
                    'mencegah orang lain menjadi korban.'
                )
            }
        }
    },
    {
        'id': 7,
        'tema': 'Privasi',
        'judul': 'Salah Kirim, Salah Besar!',
        'situasi': (
            'Kamu lagi sibuk mengirim dokumen peserta untuk sebuah kegiatan. '
            'Karena terburu-buru, kamu langsung menekan tombol Kirim tanpa '
            'memeriksa alamat penerimanya.\n\n'
            'Beberapa menit kemudian... DEG! Kamu baru sadar kalau dokumen '
            'tersebut terkirim kepada orang yang salah!\n\n'
            'Padahal, dokumen itu berisi data pribadi peserta yang nggak boleh '
            'dibagikan sembarangan. Kamu sudah mencoba menghubungi penerima, '
            'tetapi belum mendapat balasan. Duh, harus bagaimana, nih?'
        ),
        'pertanyaan': 'Apa tindakan paling tepat dalam situasi tersebut?',
        'pilihan': {
            'A': {
                'teks': 'Segera hubungi penerima untuk meminta dokumen tersebut dihapus, lalu laporkan kejadian sesuai prosedur yang berlaku.',
                'skor': 3,
                'alasan': (
                    'Nah, ini langkah paling tepat! Kamu berusaha membatasi '
                    'risiko kebocoran data sekaligus memastikan kejadian '
                    'tersebut ditangani sesuai prosedur. Jangan didiamkan, ya!'
                )
            },
            'B': {
                'teks': 'Hapus pesan dari HP sendiri dan berharap penerima belum membuka dokumennya.',
                'skor': 1,
                'alasan': (
                    'Sayangnya, menghapus pesan dari HP sendiri nggak otomatis '
                    'menghapus dokumen di perangkat penerima. Berharap penerima '
                    'belum membukanya juga bukan solusi. Kamu tetap perlu '
                    'menghubungi pihak terkait dan melaporkan kejadian tersebut.'
                )
            },
            'C': {
                'teks': 'Langsung kirim dokumen yang benar agar penerima mengetahui bahwa dokumen sebelumnya salah kirim.',
                'skor': 2,
                'alasan': (
                    'Lumayan, karena kamu berusaha menjelaskan kesalahan '
                    'pengiriman. Tapi, dokumen pertama masih berpotensi diakses '
                    'oleh penerima yang salah. Jadi, risikonya tetap harus '
                    'ditangani lebih lanjut.'
                )
            },
            'D': {
                'teks': 'Meminta teman satu tim menghubungi penerima agar masalah selesai tanpa perlu membuat laporan.',
                'skor': 0,
                'alasan': (
                    'Meminta bantuan teman sebenarnya boleh saja. Namun, '
                    'menghindari laporan bukan tindakan yang tepat. Insiden '
                    'tetap perlu dilaporkan agar risiko kebocoran data bisa '
                    'ditangani dengan benar.'
                )
            }
        }
    },
    {
        'id': 8,
        'tema': 'Incident Reporting',
        'judul': 'Namanya Mirip, Risikonya Nggak Main-Main!',
        'situasi': (
            'Kamu lagi mengirim dokumen berisi informasi pelanggan kepada rekan '
            'kerja. Karena pekerjaan sedang menumpuk, kamu nggak terlalu '
            'memperhatikan nama penerimanya dan langsung menekan tombol Kirim.\n\n'
            'Beberapa menit kemudian, kamu baru sadar bahwa dokumen tersebut '
            'terkirim kepada orang dengan nama yang mirip dengan rekan kerja '
            'yang seharusnya menerima dokumen itu!\n\n'
            'Kamu mengecek ulang pesan tersebut dan ternyata dokumennya berisi '
            'data pelanggan. Waduh, ini bukan salah kirim biasa! Kamu ingin '
            'segera memperbaiki kesalahan, tetapi juga nggak ingin membuat '
            'masalah semakin besar.'
        ),
        'pertanyaan': 'Apa tindakan paling tepat dalam situasi tersebut?',
        'pilihan': {
            'A': {
                'teks': 'Segera hubungi penerima untuk meminta dokumen dihapus, lalu laporkan kepada pihak yang bertanggung jawab dan ikuti prosedur penanganannya.',
                'skor': 3,
                'alasan': (
                    'Ini jawaban paling tepat! Kamu berusaha membatasi risiko '
                    'penyalahgunaan informasi pelanggan sekaligus memastikan '
                    'insiden ditangani sesuai prosedur. Gerak cepat itu penting!'
                )
            },
            'B': {
                'teks': 'Mengirim pesan kepada penerima agar dokumennya diabaikan, lalu menunggu balasan.',
                'skor': 1,
                'alasan': (
                    'Meminta penerima mengabaikan dokumen nggak menjamin '
                    'dokumen tersebut dihapus atau nggak digunakan. Menunggu '
                    'balasan saja juga bisa memperlambat penanganan insiden.'
                )
            },
            'C': {
                'teks': 'Menghapus pesan dari kotak terkirim dan berharap dokumen tidak bisa diakses penerima lagi.',
                'skor': 0,
                'alasan': (
                    'Sayangnya, menghapus pesan dari kotak terkirim bukan '
                    'berarti dokumen di perangkat penerima ikut hilang. '
                    'Insiden tersebut juga tetap perlu dilaporkan.'
                )
            },
            'D': {
                'teks': 'Segera memberi tahu atasan atau pihak yang bertanggung jawab, tetapi tidak menghubungi penerima karena takut memperburuk keadaan.',
                'skor': 2,
                'alasan': (
                    'Melapor kepada pihak yang tepat sudah merupakan langkah '
                    'yang bagus. Namun, penanganan juga perlu mempertimbangkan '
                    'cara membatasi akses penerima yang salah terhadap dokumen tersebut.'
                )
            }
        }
    },
    {
        'id': 9,
        'tema': 'Privasi',
        'judul': 'Unggahan yang Sudah Dihapus',
        'situasi': (
            'Hari ini kamu lagi happy banget karena baru saja memenangkan lomba! '
            'Dengan bangga, kamu mengunggah foto sertifikat ke Instagram.\n\n'
            'Awalnya semuanya aman dan menyenangkan. Sampai beberapa jam kemudian, '
            'saat memeriksa postingan sendiri, kamu baru sadar bahwa nomor '
            'identitas peserta terlihat jelas di sertifikat itu!\n\n'
            'Kamu langsung menghapus postingan tersebut. Tapi, bagaimana kalau '
            'ada orang yang sudah mengambil screenshot atau menyebarkan fotonya? '
            'Kamu mulai khawatir karena nomor identitas tersebut bukan informasi '
            'yang boleh dibagikan sembarangan.'
        ),
        'pertanyaan': 'Apa tindakan paling tepat dalam situasi tersebut?',
        'pilihan': {
            'A': {
                'teks': 'Nggak perlu melakukan apa-apa karena postingannya sudah dihapus dari profil.',
                'skor': 1,
                'alasan': (
                    'Menghapus postingan memang langkah awal yang bagus. Tapi, '
                    'belum tentu nggak ada orang yang sudah menyimpan atau '
                    'menyebarkan fotonya. Jadi, jangan langsung menganggap '
                    'masalahnya selesai, ya!'
                )
            },
            'B': {
                'teks': 'Langsung mengganti password Instagram dan semua akun media sosial lainnya agar data tetap aman.',
                'skor': 1,
                'alasan': (
                    'Mengganti password nggak bisa menarik kembali nomor '
                    'identitas yang sudah terlihat di foto. Langkah ini lebih '
                    'tepat jika ada tanda-tanda akunmu diakses orang lain. '
                    'Untuk kasus ini, kamu perlu fokus menilai risiko '
                    'informasi yang sudah terungkap.'
                )
            },
            'C': {
                'teks': 'Memeriksa kemungkinan foto disimpan atau disebarkan ulang, menilai risiko informasi yang terungkap, lalu menghubungi penyelenggara lomba jika diperlukan.',
                'skor': 3,
                'alasan': (
                    'Nah, ini langkah paling tepat! Menghapus postingan saja '
                    'belum tentu cukup. Dengan memeriksa kemungkinan penyebaran '
                    'dan menilai risikonya, kamu bisa menentukan langkah '
                    'selanjutnya untuk melindungi data pribadi.'
                )
            },
            'D': {
                'teks': 'Mengirim pesan kepada semua pengikut dan meminta mereka menghapus foto jika sempat menyimpannya.',
                'skor': 2,
                'alasan': (
                    'Niatnya bagus dan bisa membantu mengurangi penyebaran. '
                    'Tapi, kamu nggak bisa memastikan semua salinan benar-benar '
                    'terhapus. Kamu tetap perlu menilai risiko dari informasi '
                    'yang sudah terungkap.'
                )
            }
        }
    },
    {
        'id': 10,
        'tema': 'Password',
        'judul': 'Satu Password untuk Semua, Bahayanya Juga untuk Semua',
        'situasi': (
            'Kamu lagi santai memeriksa notifikasi ketika muncul peringatan '
            'bahwa password yang biasa kamu gunakan ternyata bocor dalam '
            'sebuah insiden keamanan.\n\n'
            'Masalahnya, password tersebut nggak cuma dipakai untuk satu akun. '
            'Kamu juga menggunakannya untuk marketplace, e-wallet, media sosial, '
            'dan email.\n\n'
            'Kamu pun sadar, kalau satu akun berhasil diakses orang lain, '
            'akun-akun lainnya bisa ikut terancam. Waduh, jangan sampai semuanya '
            'ikut kena!'
        ),
        'pertanyaan': 'Akun mana yang sebaiknya kamu amankan lebih dulu?',
        'pilihan': {
            'A': {
                'teks': 'E-wallet, karena ada saldo di dalamnya.',
                'skor': 2,
                'alasan': (
                    'Melindungi saldo memang penting. Tapi, kalau email utama '
                    'masih menggunakan password yang bocor, penyerang mungkin '
                    'bisa menggunakannya untuk mengakses atau mengatur ulang '
                    'password akun lainnya.'
                )
            },
            'B': {
                'teks': 'Media sosial terlebih dahulu karena khawatir akun digunakan untuk aktivitas yang merugikan.',
                'skor': 1,
                'alasan': (
                    'Kekhawatiranmu masuk akal. Tapi, mengamankan media sosial '
                    'saja belum menyelesaikan risiko pada akun penting lainnya '
                    'yang masih menggunakan password yang sama.'
                )
            },
            'C': {
                'teks': 'Marketplace terlebih dahulu karena menyimpan alamat rumah dan riwayat belanja.',
                'skor': 0,
                'alasan': (
                    'Data pribadi memang penting untuk dilindungi. Namun, '
                    'mengamankan marketplace terlebih dahulu belum mengatasi '
                    'risiko akses ke akun lain yang menggunakan password sama.'
                )
            },
            'D': {
                'teks': 'Email utama terlebih dahulu, lalu mengganti password akun lain yang menggunakan password sama dan mengaktifkan 2FA.',
                'skor': 3,
                'alasan': (
                    'Tepat sekali! Email sering digunakan untuk mengatur ulang '
                    'password akun lain. Amankan email terlebih dahulu, lalu '
                    'gunakan password berbeda untuk setiap akun dan aktifkan '
                    'autentikasi dua faktor. Satu password untuk semua akun? '
                    'Wah, jangan sampai!'
                )
            }
        }
    },
    {
        'id': 11,
        'tema': 'Privasi',
        'judul': '"Eh, Kodenya Boleh Minta Nggak?"',
        'situasi': (
            'Kamu tiba-tiba menerima kode verifikasi WhatsApp enam digit, padahal '
            'kamu nggak sedang mencoba login di perangkat lain.\n\n'
            'Belum sempat berpikir panjang, masuk chat dari seorang teman:\n\n'
            '"Eh, maaf ya. Tadi aku salah memasukkan nomor waktu login. Bisa '
            'kirim kode yang barusan masuk nggak?"\n\n'
            'Kamu mulai merasa ada yang aneh. Kalau memang salah nomor, kok '
            'bisa pas banget kode verifikasi masuk ke HP-mu?'
        ),
        'pertanyaan': 'Apa yang akan kamu lakukan?',
        'pilihan': {
            'A': {
                'teks': 'Langsung mengirim kode karena orang tersebut adalah teman sendiri.',
                'skor': 0,
                'alasan': (
                    'Waduh, jangan! Kode verifikasi itu rahasia. Jika diberikan '
                    'kepada orang lain, kode tersebut bisa digunakan untuk '
                    'mencoba mengambil alih akun WhatsApp-mu. Kenal orangnya '
                    'bukan berarti aman untuk membagikan kode!'
                )
            },
            'B': {
                'teks': 'Mengirim sebagian kode saja, misalnya tiga digit pertama.',
                'skor': 1,
                'alasan': (
                    'Niatnya mungkin ingin lebih hati-hati, tetapi tetap saja '
                    'membagikan kode bukan tindakan yang aman. Jangan berikan '
                    'kode verifikasi dalam bentuk apa pun kepada orang lain.'
                )
            },
            'C': {
                'teks': 'Nggak memberikan kode, lalu menghubungi teman melalui nomor yang biasa digunakan untuk memastikan identitasnya. Setelah itu, mengaktifkan verifikasi dua langkah.',
                'skor': 3,
                'alasan': (
                    'Mantap! Kamu nggak langsung percaya, memastikan identitas '
                    'teman melalui jalur komunikasi yang sudah dikenal, dan '
                    'menambah perlindungan akun dengan verifikasi dua langkah. '
                    'Aman dulu, baru tenang!'
                )
            },
            'D': {
                'teks': 'Mengabaikan chat dan melanjutkan aktivitas seperti biasa.',
                'skor': 2,
                'alasan': (
                    'Cukup aman karena kamu nggak membagikan kode. Tapi, '
                    'permintaan kode yang nggak biasa sebaiknya tetap '
                    'ditindaklanjuti dengan memastikan keamanan akunmu.'
                )
            }
        }
    },
    {
        'id': 12,
        'tema': 'Password',
        'judul': 'Banknya Asli atau Cuma Mirip?',
        'situasi': (
            'Kamu lagi buru-buru memeriksa saldo ketika menerima tautan yang '
            'tampak seperti situs resmi bank. Logo, warna, dan tampilannya '
            'terlihat sama seperti situs yang biasa kamu gunakan.\n\n'
            'Tanpa curiga, kamu membuka halaman tersebut. Situs itu meminta '
            'password dan kode verifikasi dua faktor (2FA) untuk melanjutkan.\n\n'
            'Belakangan baru diketahui bahwa situs tersebut ternyata palsu '
            'dan dibuat untuk mencuri informasi login pengguna!'
        ),
        'pertanyaan': 'Metode login mana yang paling kuat untuk menghadapi situasi seperti ini?',
        'pilihan': {
            'A': {
                'teks': 'Kode OTP melalui SMS.',
                'skor': 0,
                'alasan': (
                    'Kelihatannya aman, tetapi OTP melalui SMS masih bisa '
                    'disalahgunakan. Misalnya, jika kamu tertipu dan memasukkan '
                    'kode ke situs palsu, penyerang bisa mencoba menggunakan '
                    'kode tersebut untuk mengakses akun.'
                )
            },
            'B': {
                'teks': 'Kode dari aplikasi autentikator.',
                'skor': 2,
                'alasan': (
                    'Lebih kuat daripada OTP SMS, tetapi tetap ada risiko. '
                    'Kalau kamu tertipu dan memasukkan kode ke situs palsu, '
                    'penyerang bisa saja langsung memanfaatkannya.'
                )
            },
            'C': {
                'teks': 'Kode verifikasi yang dikirim melalui email.',
                'skor': 1,
                'alasan': (
                    'Lumayan, tetapi masih memiliki risiko. Kalau akun emailmu '
                    'ikut diakses orang lain atau kamu memasukkan kode ke situs '
                    'palsu, perlindungannya bisa ikut terancam.'
                )
            },
            'D': {
                'teks': 'Passkey atau security key fisik.',
                'skor': 3,
                'alasan': (
                    'Nah, ini pilihan paling kuat untuk menghadapi phishing! '
                    'Passkey dan security key dirancang agar proses autentikasi '
                    'terikat dengan situs atau layanan yang benar. Jadi, keduanya '
                    'lebih tahan terhadap situs palsu yang hanya meniru tampilan '
                    'situs resmi.'
                )
            }
        }
    },
    {
        'id': 13,
        'tema': 'Incident Reporting',
        'judul': 'Diskon Besar atau Jebakan',
        'situasi': (
            'Kamu lagi jalan-jalan di pusat perbelanjaan ketika melihat poster '
            'promosi yang menawarkan diskon besar-besaran. Di bagian bawah poster '
            'ada kode QR yang katanya bisa dipindai untuk melihat detail promo.\n\n'
            'Karena penasaran, kamu langsung memindai kode tersebut. Tapi, '
            'bukannya menampilkan informasi diskon, halaman yang terbuka justru '
            'meminta kamu login ke akun email.\n\n'
            'Kamu mulai merasa ada yang nggak beres. Toh, dari awal kamu cuma '
            'mau lihat promo, bukan masuk ke akun apa pun. Untungnya, kamu '
            'belum memasukkan email maupun password.'
        ),
        'pertanyaan': 'Apa yang akan kamu lakukan?',
        'pilihan': {
            'A': {
                'teks': 'Tetap login karena posternya terlihat resmi sehingga seharusnya aman.',
                'skor': 0,
                'alasan': (
                    'Waduh, jangan buru-buru percaya! Penipu juga bisa membuat '
                    'poster dan halaman login yang terlihat meyakinkan. '
                    'Memasukkan email dan password ke situs yang nggak jelas '
                    'bisa membahayakan akunmu.'
                )
            },
            'B': {
                'teks': 'Memasukkan alamat email saja untuk memastikan halaman tersebut asli atau tidak.',
                'skor': 1,
                'alasan': (
                    'Kelihatannya aman karena cuma email, tetapi kamu tetap '
                    'membagikan informasi pribadi kepada pihak yang belum jelas. '
                    'Kalau sudah curiga, jangan menguji situs tersebut dengan '
                    'data pribadimu sendiri!'
                )
            },
            'C': {
                'teks': 'Menutup halaman dan melanjutkan aktivitas seperti biasa.',
                'skor': 2,
                'alasan': (
                    'Bagus, kamu berhasil menghindari jebakan karena nggak '
                    'memasukkan informasi apa pun. Tapi, kalau QR tersebut '
                    'memang mencurigakan, sebaiknya laporkan agar bisa '
                    'diperiksa oleh pihak terkait.'
                )
            },
            'D': {
                'teks': 'Menutup halaman, nggak memasukkan data apa pun, memeriksa promo melalui sumber resmi, lalu melaporkan QR yang mencurigakan kepada pihak terkait.',
                'skor': 3,
                'alasan': (
                    'Pilihan paling mantap! Kamu melindungi akun sendiri, '
                    'memastikan informasi melalui sumber resmi, dan membantu '
                    'mencegah orang lain terkena jebakan yang sama. '
                    'Keamanan bukan cuma soal melindungi diri sendiri!'
                )
            }
        }
    },
    {
        'id': 14,
        'tema': 'Incident Reporting',
        'judul': 'Jadwal Kerja atau Minta Data Pribadi?',
        'situasi': (
            'Kamu baru saja mengunduh aplikasi untuk melihat jadwal kerja agar '
            'nggak salah masuk shift. Tapi, saat pertama kali dibuka, aplikasi '
            'tersebut langsung meminta akses ke kontak, mikrofon, lokasi, bahkan '
            'semua file di HP-mu.\n\n'
            'Kamu mulai merasa ada yang aneh. Aplikasi tersebut cuma digunakan '
            'untuk melihat jadwal kerja, tetapi izin yang diminta banyak banget.\n\n'
            'Selain itu, kamu juga belum yakin apakah aplikasi tersebut benar-benar '
            'dibuat oleh pengembang yang tepercaya.'
        ),
        'pertanyaan': 'Apa yang akan kamu lakukan?',
        'pilihan': {
            'A': {
                'teks': 'Memberikan semua izin yang diminta agar aplikasi bisa langsung digunakan.',
                'skor': 0,
                'alasan': (
                    'Waduh, jangan asal klik Izinkan! Izin aplikasi seharusnya '
                    'sesuai dengan fungsi yang dibutuhkan. Memberikan akses '
                    'berlebihan kepada aplikasi yang belum jelas keamanannya '
                    'bisa membahayakan privasimu.'
                )
            },
            'B': {
                'teks': 'Memeriksa ulasan, identitas pengembang, dan sumber unduhan. Jika tetap mencurigakan, hentikan penggunaan dan laporkan.',
                'skor': 3,
                'alasan': (
                    'Nah, ini pilihan paling tepat! Kamu nggak langsung percaya '
                    'begitu saja. Dengan memeriksa sumber aplikasi dan melaporkan '
                    'hal yang mencurigakan, kamu membantu melindungi data pribadi '
                    'sekaligus mencegah orang lain menjadi korban.'
                )
            },
            'C': {
                'teks': 'Mengabaikan permintaan izin karena aplikasi tersebut direkomendasikan oleh teman.',
                'skor': 1,
                'alasan': (
                    'Rekomendasi teman memang bisa bikin lebih yakin, tetapi '
                    'bukan berarti aplikasinya pasti aman. Temanmu juga bisa '
                    'saja belum mengetahui risiko dari aplikasi tersebut.'
                )
            },
            'D': {
                'teks': 'Mengirim file instalasi aplikasi kepada teman dan meminta dia mencobanya terlebih dahulu.',
                'skor': 2,
                'alasan': (
                    'Niatnya ingin memastikan keamanan aplikasi, tetapi jangan '
                    'jadikan teman sebagai bahan percobaan. Kalau aplikasinya '
                    'berbahaya, perangkat temanmu juga bisa ikut terdampak. '
                    'Lebih baik periksa sumber dan reputasi pengembangnya dulu.'
                )
            }
        }
    },
    {
        'id': 15,
        'tema': 'Password',
        'judul': 'OTP Darurat, Jangan Panik!',
        'situasi': (
            'Kamu lagi santai menunggu ojol ketika HP tiba-tiba berdering.\n\n'
            '"Selamat sore, Kak. Saya dari layanan pelanggan. Kami mendeteksi '
            'aktivitas login yang mencurigakan di akun Kakak."\n\n'
            'Belum sempat memahami situasinya, masuk SMS berisi kode OTP. '
            'Orang di telepon langsung melanjutkan:\n\n'
            '"Untuk mengamankan akun, mohon sebutkan kode OTP yang baru saja dikirim."\n\n'
            'Kamu juga menerima notifikasi percobaan login yang bukan kamu '
            'lakukan. Penelepon tersebut terdengar meyakinkan dan terus mendesak:\n\n'
            '"Kalau terlambat, akun Kakak bisa bermasalah."'
        ),
        'pertanyaan': 'Apa yang akan kamu lakukan?',
        'pilihan': {
            'A': {
                'teks': 'Langsung menyebutkan OTP agar akun cepat diamankan.',
                'skor': 0,
                'alasan': (
                    'Jangan sampai panik membuatmu memberikan kode rahasia! '
                    'OTP digunakan untuk memverifikasi akses ke akun. Jika '
                    'diberikan kepada orang lain, akunmu bisa terancam. '
                    'Desakan dan rasa panik sering digunakan penipu agar '
                    'korban segera memberikan kode.'
                )
            },
            'B': {
                'teks': 'Menutup telepon, nggak memberikan OTP, lalu memeriksa akun melalui aplikasi atau nomor layanan resmi yang kamu cari sendiri.',
                'skor': 3,
                'alasan': (
                    'Hero mode activated! Kamu nggak memberikan OTP, nggak '
                    'terpancing rasa panik, dan memilih memeriksa situasi '
                    'melalui jalur resmi. Kalau ada percobaan login mencurigakan, '
                    'segera amankan akun melalui layanan resminya.'
                )
            },
            'C': {
                'teks': 'Meminta penelepon menyebutkan data pribadimu terlebih dahulu. Jika benar, baru mempertimbangkan memberikan OTP.',
                'skor': 1,
                'alasan': (
                    'Kedengarannya seperti langkah yang hati-hati, tetapi '
                    'belum tentu aman. Nama, nomor telepon, atau informasi '
                    'dasar lainnya bisa saja sudah diketahui penipu. Ingat, '
                    'OTP tetap rahasia, siapa pun yang meminta!'
                )
            },
            'D': {
                'teks': 'Memblokir nomor penelepon, lalu melanjutkan aktivitas tanpa memeriksa akun.',
                'skor': 2,
                'alasan': (
                    'Kamu berhasil menghindari jebakan OTP. Tapi, jangan lupa '
                    'notifikasi login mencurigakan tadi tetap perlu diperiksa '
                    'melalui aplikasi atau layanan resmi. Jangan cuma blokir '
                    'nomornya lalu berharap semuanya baik-baik saja!'
                )
            }
        }
    }
]
