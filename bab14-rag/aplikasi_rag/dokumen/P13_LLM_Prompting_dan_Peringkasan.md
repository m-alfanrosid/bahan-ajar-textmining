# Naskah Kuliah P13: LLM, Prompting, dan Peringkasan

## P13-S01

Assalamu’alaikum warahmatullahi wabarakatuh. Selamat datang di pertemuan ketiga belas. Hari ini kita membahas model bahasa besar atau LLM: bagaimana memberinya perintah, bagaimana memakainya untuk memberi label dan meringkas teks, dan bagaimana mengukur hasilnya dengan jujur. Di akhir, kita membahas risiko yang menyertainya, dan nilai tabayyun yang sangat relevan dengan teknologi ini.

## P13-S02

Setelah pertemuan ini, Anda diharapkan mampu merancang prompt zero-shot, few-shot, dan keluaran JSON; mengevaluasi LLM sebagai anotator; membuat ringkasan ekstraktif dengan TextRank dan ringkasan abstraktif, lalu mengukurnya dengan ROUGE; serta menimbang halusinasi, bias, biaya, dan privasi. Materinya kita bagi tiga: LLM dan prompting, peringkasan teks, lalu risiko dan etika.

## P13-S03

Coba perhatikan kalimat di layar. Hanya satu perintah: tentukan sentimen ulasan, jawab satu kata. Sejak pertemuan empat kita melatih model dengan dua ribu sembilan puluh enam ulasan berlabel. Sekarang ada model yang bisa langsung diberi perintah tanpa data latih. Pertanyaannya: apakah hasilnya lebih baik? Dan apa yang harus kita periksa sebelum memercayainya? Kita akan menjawabnya dengan eksperimen.

## P13-S04

Bagian pertama: LLM dan prompting. Pada dasarnya LLM adalah model yang sangat pandai menebak kata berikutnya. Karena dilatih pada teks yang sangat banyak, satu model bisa mengerjakan banyak tugas, dan tugas itu kita atur lewat prompt.

## P13-S05

Di pertemuan sebelas kita mengenal BERT dan IndoBERT. BERT adalah encoder yang membaca dua arah dan dilatih menebak kata yang ditutup. Ukurannya ratusan juta parameter, dan kita melakukan fine-tuning untuk setiap tugas. LLM seperti GPT, Llama, Qwen, atau Claude adalah decoder yang membaca dari kiri ke kanan dan dilatih menebak kata berikutnya. Ukurannya miliaran parameter, dipakai cukup dengan prompt, dan keluarannya berupa teks bebas. Agar patuh pada perintah, LLM dilatih lagi dengan pasangan perintah dan jawaban, yang disebut instruction tuning, lalu diselaraskan dengan umpan balik manusia. Hasilnya model yang bisa kita ajak bekerja dengan bahasa sehari-hari.

## P13-S06

Untuk bahasa Indonesia ada beberapa pilihan. SEA-LION dari AI Singapore dilatih khusus untuk bahasa-bahasa Asia Tenggara. Sahabat-AI dari Indosat Ooredoo Hutchison dan GoTo dibangun di atas SEA-LION dan berfokus pada bahasa Indonesia serta bahasa daerah. Model terbuka seperti Qwen, Llama, dan Gemma tersedia dalam ukuran kecil yang muat di Colab. Sedangkan GPT, Claude, dan Gemini dipakai lewat API, artinya data kita dikirim ke penyedia. Aturan praktisnya: pakai model terbuka kecil untuk data sensitif dan eksperimen murah, pakai API bila butuh kualitas tertinggi dan datanya boleh keluar. Daftar model berubah sangat cepat, jadi selalu baca kartu modelnya.

## P13-S07

Prompt yang baik punya lima bagian. Peran: siapa model itu, misalnya anotator sentimen. Tugas: apa yang harus dikerjakan. Konteks: definisi dan batasan, misalnya apa yang dimaksud neutral. Contoh: beberapa pasangan teks dan label. Dan format: bentuk jawaban yang kita inginkan, misalnya JSON. Perhatikan baris definisi neutral di contoh ini. Sebentar lagi kita akan melihat mengapa baris itu sangat penting.

## P13-S08

Ada tiga teknik dasar. Zero-shot hanya berisi instruksi tanpa contoh. Few-shot menambahkan beberapa contoh berlabel di dalam prompt, biasanya tiga sampai delapan, seimbang antarkelas. Chain-of-thought meminta model menalar langkah demi langkah sebelum menjawab, yang membantu pada soal yang butuh penalaran. Untuk anotasi, atur temperature ke nol agar jawabannya stabil, dan simpan versi prompt seperti Anda menyimpan kode. Satu hal penting: pilih prompt dan contoh few-shot dengan data validasi, bukan data uji. Prinsipnya sama dengan memilih hiperparameter di pertemuan enam.

## P13-S09

Jawaban LLM berupa teks bebas, jadi kita minta dalam format JSON agar mudah diolah program. Fungsi parse di layar mencoba membaca JSON, lalu memeriksa apakah labelnya termasuk tiga label yang sah. Bila tidak, hasilnya None. Jawaban yang gagal format jangan dibuang diam-diam. Hitung dan laporkan, karena itu juga bagian dari kinerja model.

## P13-S10

Sekarang eksperimennya. Kita ambil enam puluh teks dari data uji SmSA, dua puluh per kelas, dengan seed empat puluh dua. Model pembanding adalah TF-IDF dan SVM dari pertemuan enam, yang dilatih dengan dua ribu sembilan puluh enam teks. Di enam puluh teks ini, SVM mencapai akurasi nol koma delapan, F1 makro nol koma tujuh sembilan tujuh, dan kappa nol koma tujuh. LLM, dalam hal ini Claude dengan prompt zero-shot satu kata, dijalankan sekali tanpa melihat label emas. Hasilnya akurasi nol koma sembilan, F1 makro nol koma delapan sembilan lima, dan kappa nol koma delapan lima. Unggul hampir sepuluh poin tanpa satu pun contoh berlabel. Tetapi hati-hati. SmSA terbit tahun dua ribu sembilan belas dan tersedia publik, sehingga bisa jadi sudah masuk ke data latih LLM. Ini disebut kontaminasi. Sampel enam puluh teks juga kecil. Jadi angka ini belum bisa disebut perbandingan yang adil.

## P13-S11

Mari lihat di mana LLM salah. Matriks konfusi menunjukkan semua kelas positive dan negative benar, dua puluh dari dua puluh. Keenam kesalahan ada di kelas neutral: empat dianggap positive dan dua dianggap negative. Contohnya, bukalapak sedang membuka promo besar-besaran. Menurut pedoman anotasi SmSA, ini informasi atau iklan, jadi neutral. LLM membaca nada positifnya. Pelajarannya: masalahnya bukan kepintaran model, melainkan definisi label. Tuliskan definisi neutral di prompt, beri contoh few-shot neutral, lalu uji ulang di data validasi.

## P13-S12

Dari eksperimen tadi, ada empat praktik baik bila LLM dipakai sebagai anotator. Pertama, siapkan sampel emas yang dianotasi manusia, lima puluh sampai seratus teks. Kedua, ukur kappa antara LLM dan manusia, lalu bandingkan dengan kappa antar-manusia dari pertemuan tiga. Ketiga, audit sebagian label LLM secara acak, terutama kelas yang sulit. Keempat, laporkan model, versi, prompt, tanggal, dan biayanya. LLM juga sering dipakai sebagai penilai jawaban model lain. Ada bias yang sudah dikenal: lebih suka jawaban panjang, jawaban di urutan pertama, dan jawaban dari keluarga modelnya sendiri. Karena itu, acak urutannya, batasi panjangnya, dan tetap bandingkan dengan penilaian manusia.

## P13-S13

Bagian kedua: peringkasan teks. Ada dua pendekatan: memilih kalimat yang sudah ada, atau menulis kalimat baru.

## P13-S14

Ringkasan ekstraktif memilih kalimat penting dari teks asli. Kelebihannya setia pada sumber, murah, dan mudah dijelaskan. Kelemahannya kaku dan kalimatnya bisa terlepas dari konteks. Baseline yang sederhana tetapi kuat adalah Lead-2, yaitu dua kalimat pertama. Ringkasan abstraktif menulis kalimat baru, misalnya dengan LLM atau IndoBART. Hasilnya lebih ringkas dan lancar, tetapi bisa berhalusinasi. Untuk latihan, kita memakai lima berita fiktif tentang Kabupaten Sukamaju, masing-masing tujuh kalimat, dengan ringkasan rujukan dua kalimat yang ditulis khusus untuk mata kuliah ini.

## P13-S15

TextRank adalah PageRank untuk kalimat. Setiap kalimat menjadi simpul dan diwakili vektor TF-IDF. Kemiripan kosinus antar-kalimat menjadi bobot sisi. Lalu PageRank memberi skor tinggi pada kalimat yang mirip dengan banyak kalimat lain, karena dianggap mewakili isi teks. Grafik menunjukkan skor tujuh kalimat berita B1 tentang jalan rusak. K1 mendapat nol koma dua dua tiga dan K2 nol koma dua satu empat, jadi keduanya terpilih. Kebetulan, hasilnya sama dengan Lead-2. Rumus di kanan bawah dihitung dengan iterasi. Anda bisa melihat iterasinya satu per satu di lembar TextRank pada file Excel.

## P13-S16

Bagaimana mengukur ringkasan? Metrik yang paling umum adalah ROUGE. ROUGE-1 menghitung kata yang sama antara ringkasan dan rujukan. Untuk berita B1, rujukan berisi dua puluh delapan token dan ringkasan LLM tiga puluh lima token. Ada lima belas kata yang cocok, jadi presisinya lima belas per tiga puluh lima, recall-nya lima belas per dua puluh delapan, dan F1 nol koma empat tujuh enam. ROUGE-2 menghitung pasangan dua kata; hanya delapan yang cocok, sehingga F1-nya nol koma dua enam dua. ROUGE-L memakai subbarisan bersama terpanjang, sehingga urutan kata ikut diperhitungkan; panjangnya tiga belas dan F1-nya nol koma empat satu tiga. Semua angka ini bisa Anda hitung ulang dengan tangan di file Excel.

## P13-S17

Ini hasil rata-rata pada lima berita. Lead-2 mendapat ROUGE-1 nol koma empat satu lima, TextRank nol koma tiga sembilan, dan ringkasan abstraktif LLM nol koma enam dua lima. TextRank tidak selalu mengalahkan Lead-2, karena berita memang menaruh informasi terpenting di awal. LLM tinggi karena kalimat barunya bisa menggabungkan angka dari beberapa kalimat, persis seperti rujukan. Namun ada catatan jujur: rujukan dan ringkasan LLM sama-sama disiapkan untuk materi ini, sehingga gayanya bisa mirip dan skor LLM kemungkinan terlalu tinggi. Ingat juga batas ROUGE: hanya menghitung kata yang sama. Sinonim tidak dihargai, dan angka yang salah tidak dihukum. Karena itu ROUGE dilengkapi BERTScore yang berbasis embedding, dan penilaian manusia.

## P13-S18

Bagian ketiga: risiko dan etika. Kalimat kuncinya: lancar belum tentu benar.

## P13-S19

Risiko utama LLM adalah halusinasi, yaitu menulis fakta yang tidak ada di sumber. Contoh di layar sengaja dibuat untuk ilustrasi. Sumber menyebut kebocoran akibat galian proyek dan delapan ribu pelanggan terdampak. Ringkasan yang berhalusinasi menulis gempa dan dua belas ribu pelanggan. Kalimatnya lancar dan meyakinkan, tetapi salah. Ada tiga cara mengatasinya. Pertama, cek setiap angka dan nama di ringkasan; pastikan ada di sumber, misalnya dengan NER dari pertemuan sebelas. Kedua, beri sumber di prompt dan minta model hanya memakai teks itu; inilah gagasan RAG yang kita pelajari minggu depan. Ketiga, untuk keputusan penting, ringkasan harus dibaca ulang oleh manusia.

## P13-S20

Selain halusinasi, ada tiga risiko lain. Bias: model belajar dari teks internet, sehingga stereotip gender, suku, agama, dan daerah bisa terbawa. Uji kinerjanya per kelompok, bukan hanya rata-rata. Biaya: API dibayar per token. Hitunglah jumlah teks dikali panjang prompt dikali harga per token sebelum menjalankan ribuan teks. Model terbuka memang gratis, tetapi butuh GPU dan waktu. Privasi: teks aduan, rekam medis, atau percakapan pengguna bisa memuat data pribadi, dan Undang-Undang Nomor dua puluh tujuh tahun dua ribu dua puluh dua tentang Pelindungan Data Pribadi berlaku. Anonimkan data terlebih dahulu, atau gunakan model lokal.

## P13-S21

Allah berfirman dalam surah Al-Hujurat ayat enam: wahai orang-orang yang beriman, jika seorang fasik datang kepadamu membawa berita penting, maka telitilah kebenarannya, agar kamu tidak mencelakakan suatu kaum karena ketidaktahuanmu, yang berakibat kamu menyesali perbuatanmu itu. Keluaran LLM adalah berita yang lancar, tetapi belum tentu benar. Tabayyun berarti memeriksa ulang ke sumber sebelum menyebarkan atau memutuskan, terutama bila menyangkut nama baik orang lain. Sebagai ilmuwan data muslim, ini adalah bagian dari amanah kita.

## P13-S22

Untuk praktikum dan Tugas sebelas, yang berbentuk studi kasus kelompok, ada empat langkah. Pertama, gunakan LLM secara zero-shot dan few-shot untuk memberi label seratus teks dari dataset tim. Kedua, bandingkan akurasi, F1 makro, dan kappa terhadap label manusia dan model dari tugas sebelumnya. Ketiga, ringkas lima teks panjang dengan TextRank dan LLM, lalu ukur dengan ROUGE. Keempat, catat temuan halusinasi, bias, biaya, dan risiko privasi. Kumpulkan notebook dan laporan studi kasus sebelum pertemuan empat belas. Jangan kirim data pribadi ke API, dan laporkan model, versi, serta prompt yang Anda pakai.

## P13-S23

Mari kita rangkum. Prompt yang baik memuat peran, tugas, definisi, contoh, dan format keluaran. LLM zero-shot mencapai F1 makro nol koma delapan sembilan lima dibanding SVM nol koma tujuh sembilan tujuh pada enam puluh teks, tetapi waspadai kontaminasi data. Pada peringkasan, ROUGE-1 Lead-2 nol koma empat satu lima, TextRank nol koma tiga sembilan, dan LLM nol koma enam dua lima. Dan ROUGE mengukur kata yang sama, bukan kebenaran, jadi tetaplah bertabayyun. Minggu depan kita menggabungkan pencarian dari pertemuan dua belas dengan LLM hari ini menjadi Retrieval-Augmented Generation. Terima kasih. Wassalamu’alaikum warahmatullahi wabarakatuh.
