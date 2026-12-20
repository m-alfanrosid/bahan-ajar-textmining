# Naskah Kuliah P7: Temu Kembali Informasi dan BM25

## P7-S01

Assalamu’alaikum warahmatullahi wabarakatuh. Selamat datang di pertemuan ketujuh. Sejauh ini kita mengolah teks untuk mengklasifikasikannya. Hari ini kita berpindah ke pertanyaan lain yang sama pentingnya: bagaimana menemukan dokumen yang tepat dari ribuan atau jutaan dokumen, dalam sekejap. Inilah dasar dari mesin pencari, dan nanti juga dasar dari sistem RAG yang akan kita bangun menjelang akhir semester.

## P7-S02

Setelah pertemuan ini, Anda diharapkan mampu membangun inverted index dan positional index, menghitung skor BM25 secara manual, mengevaluasi mesin pencari dengan P@k, MAP, dan nDCG, serta memperbaiki hasil pencarian dengan query expansion. Materi kita bagi tiga: indexing, pemeringkatan, lalu evaluasi dan perbaikan. Di akhir pertemuan ada Kuis 2 tentang inverted index dan BM25.

## P7-S03

Bayangkan Anda petugas yang menerima tiga puluh aduan warga, lalu mengetik kueri jalan rusak. Perhatikan aduan A06: lubang di perempatan belum juga ditambal, sudah dua pengendara celaka. Isinya jelas tentang jalan rusak, tetapi tidak memuat kata jalan maupun rusak. Akankah mesin pencari menemukannya? Lalu, dari dua belas aduan yang memuat kata jalan, mana yang harus tampil pertama? Dua pertanyaan ini akan kita jawab hari ini.

## P7-S04

Setiap sistem temu kembali informasi punya dua bagian. Bagian pertama adalah indexing, yang dikerjakan sekali di awal: koleksi dokumen dipra-proses lalu disusun menjadi inverted index. Bagian kedua adalah searching, yang terjadi setiap kali pengguna mengetik kueri: kueri dipra-proses, dicocokkan dengan index, diberi skor, lalu diurutkan. Satu aturan penting: dokumen dan kueri harus melewati pra-pemrosesan yang sama. Jika dokumen di-stem tetapi kueri tidak, kata diperbaiki pada kueri tidak akan pernah cocok dengan kata baik pada index.

## P7-S05

Pra-pemrosesan untuk pencarian mirip dengan yang kita pelajari di pertemuan dua: huruf kecil, tokenisasi, stopword, dan stemming yang bersifat opsional. Ada satu perbedaan penting. Pada analisis sentimen, kata tidak justru kita pertahankan karena membalik makna. Pada pencarian, kata tidak umumnya dibuang karena hampir tidak membantu menemukan dokumen. Stemming bisa menaikkan recall, tetapi juga bisa menyatukan kata yang maknanya berbeda. Jadi pilihan ini pun harus dibuktikan dengan metrik pencarian.

## P7-S06

Kita masuk ke bagian pertama, indexing. Mesin pencari tidak membaca semua dokumen setiap kali ada kueri. Ia membalik arah penyimpanan: dari dokumen yang berisi kata, menjadi kata yang menunjuk ke dokumen.

## P7-S07

Inilah inverted index. Bagian kiri adalah kamus, yaitu daftar term unik beserta document frequency atau df. Bagian kanan adalah posting list, yaitu daftar dokumen yang memuat term itu, diurutkan berdasarkan ID. Kata jalan muncul di dua belas aduan, sedangkan rusak hanya di dua aduan. Angka df inilah yang nanti menentukan bobot idf. Membangunnya cukup beberapa baris Python: untuk setiap kata di setiap dokumen, tambahkan ID dokumen ke posting list kata tersebut.

## P7-S08

Dengan inverted index, kueri Boolean menjadi operasi himpunan. Jalan AND rusak adalah irisan dua posting list, hasilnya A01 dan A04. Lampu OR pju adalah gabungan. Lampu AND NOT jalan adalah selisih. Karena posting list sudah terurut, irisan dihitung dengan menelusuri keduanya bersamaan, sehingga sangat cepat. Boolean retrieval tepat dan mudah diaudit, sehingga masih dipakai di pencarian hukum dan paten. Kelemahannya, tidak ada peringkat. Dokumen hanya cocok atau tidak cocok, dan A06 tetap tidak ditemukan.

## P7-S09

Bagaimana jika kita ingin mencari frasa, misalnya air pdam, bukan sekadar dokumen yang memuat kedua kata? Untuk itu index perlu menyimpan posisi setiap kata. Kueri AND menemukan tiga dokumen. Tetapi pada A15, kata pdam ada di posisi pertama dan air di posisi keempat, tidak berdampingan. Kueri frasa mensyaratkan posisi pdam sama dengan posisi air ditambah satu, sehingga hasilnya hanya A12 dan A13. Inilah positional index.

## P7-S10

Bagian kedua adalah pemeringkatan. Pengguna tidak membaca dua belas dokumen yang cocok. Mereka membaca beberapa hasil teratas. Karena itu kita butuh skor yang menyatakan seberapa cocok sebuah dokumen dengan kueri.

## P7-S11

Cara pertama sudah kita kenal dari pertemuan empat: TF-IDF dengan cosine similarity. Untuk kueri jalan rusak, A04 mendapat skor nol koma empat dua dua dan A01 nol koma tiga empat satu. Ini sudah cukup baik karena kata langka seperti rusak diberi bobot lebih besar daripada kata umum seperti jalan. Namun ada dua masalah. Frekuensi kata tumbuh linear, sehingga kata yang diulang sepuluh kali dianggap sepuluh kali lebih relevan. Dan panjang dokumen hanya diatasi lewat normalisasi cosine yang tidak bisa diatur. BM25 memperbaiki keduanya.

## P7-S12

Inilah rumus Okapi BM25. Skor sebuah dokumen adalah jumlah, untuk setiap kata kueri, dari tiga komponen. Pertama, idf: kata langka lebih bernilai. Kita memakai versi Lucene yang selalu positif. Kedua, frekuensi kata dengan parameter k1 yang mengatur kejenuhan: kemunculan pertama paling berarti, kemunculan berikutnya makin kecil tambahannya. Ketiga, normalisasi panjang dengan parameter b: dokumen yang lebih panjang dari rata-rata dihukum. Nilai yang umum dipakai adalah k1 satu koma dua dan b nol koma tujuh lima.

## P7-S13

Mari lihat efek kejenuhan. Batang abu-abu adalah frekuensi mentah seperti pada TF-IDF, yang terus naik lurus. Batang oranye adalah komponen frekuensi BM25. Dari satu ke dua kemunculan, skornya naik dari satu menjadi satu koma tiga tujuh lima. Tetapi dari lima ke sepuluh, kenaikannya kecil sekali, dan tidak akan pernah melewati k1 tambah satu, yaitu dua koma dua. Artinya, dokumen yang sengaja mengulang kata kunci dua puluh kali tidak otomatis menempati peringkat pertama.

## P7-S14

Sekarang kita hitung manual. Koleksi kita punya tiga puluh dokumen dengan panjang rata-rata enam koma lima enam tujuh token. Kata jalan punya df dua belas sehingga idf-nya nol koma sembilan nol delapan. Kata rusak punya df dua sehingga idf-nya dua koma lima satu delapan. A04 panjangnya enam token, sedikit lebih pendek dari rata-rata, sehingga nilai K-nya satu koma satu dua dua dan totalnya tiga koma lima lima satu. A01 panjangnya sembilan token, lebih panjang dari rata-rata, sehingga K-nya satu koma lima tiga tiga dan totalnya dua koma sembilan tujuh lima. Keduanya memuat kata yang sama satu kali, tetapi dokumen yang lebih pendek menang.

## P7-S15

Seberapa keras dokumen panjang dihukum ditentukan oleh b. Dengan b sama dengan nol, panjang diabaikan sehingga A04 dan A01 sama-sama tiga koma empat dua enam. Makin besar b, dokumen pendek makin diuntungkan dan dokumen panjang makin dirugikan. Pada b nol koma tujuh lima, A04 tiga koma lima lima satu dan A01 dua koma sembilan tujuh lima. Parameter k1 mengatur kecepatan jenuh. Jika k1 nol, yang dihitung hanya ada atau tidaknya kata. Dalam praktik, nilai bawaan jarang perlu diubah.

## P7-S16

Bagian ketiga adalah evaluasi dan perbaikan. Mesin pencari yang baik harus diukur, bukan dirasakan. Untuk itu kita butuh kueri uji, penilaian relevansi dari manusia, dan metrik yang memperhatikan urutan.

## P7-S17

Untuk kueri jalan rusak, penilai menandai enam dokumen yang relevan. Ini disebut relevance judgment. Kotak hijau adalah dokumen relevan pada sepuluh hasil teratas BM25. Precision at five adalah jumlah dokumen relevan di lima teratas dibagi lima: tiga per lima, nol koma enam. Recall at five adalah tiga dari enam dokumen relevan, nol koma lima. Precision at ten nol koma empat. Kelemahannya, P at k tidak peduli urutan di dalam k teratas, dan tidak tahu berapa banyak dokumen relevan yang terlewat.

## P7-S18

Average precision menjawab kelemahan itu. Kita hitung precision di setiap posisi dokumen relevan, lalu dirata-ratakan atas seluruh dokumen relevan. Dokumen relevan yang tidak pernah ditemukan, seperti A06, menyumbang nol. Untuk kueri ini, AP-nya nol koma enam satu satu. MAP adalah rata-rata AP atas semua kueri uji, sehingga satu sistem dinilai dengan satu angka. nDCG memberi bobot lebih besar pada posisi atas dengan pembagi logaritma, lalu dibandingkan dengan urutan ideal sehingga nilainya antara nol dan satu. Kelebihannya, nDCG mendukung relevansi bertingkat. Untuk kueri ini nilainya nol koma tujuh satu sembilan.

## P7-S19

Lalu bagaimana menemukan A06 yang tidak memuat kata kueri? Salah satu caranya adalah query expansion: kueri ditambah sinonim dengan bobot lebih kecil, misalnya berlubang, lubang, mengelupas, dan retak. Cara lain adalah relevance feedback dengan rumus Rocchio. Kueri digeser mendekati dokumen yang relevan dan menjauhi yang tidak. Jika penilaian tidak tersedia, kita anggap tiga hasil teratas relevan; ini disebut pseudo-relevance feedback. Pada lima kueri uji, MAP BM25 nol koma tujuh satu empat naik menjadi nol koma sembilan tujuh tiga dengan kamus sinonim. Tetapi hati-hati: kamus ini disusun untuk koleksi kecil kita, kata macet ikut memasukkan aduan parkir, dan pseudo-relevance feedback tidak membantu karena koleksinya terlalu kecil.

## P7-S20

Dalam praktik, kita jarang menulis BM25 sendiri. Tetapi angka dari pustaka bisa berbeda dari hitungan kita. Pustaka bm25s dengan varian lucene tidak memakai faktor k1 tambah satu, sehingga skornya selalu skor kita dibagi dua koma dua. Pustaka rank_bm25 memakai idf Okapi yang bisa negatif untuk kata yang sangat umum. Meski skornya berbeda, urutan teratasnya sama. Pada skala besar, Lucene, Elasticsearch, dan OpenSearch memakai BM25 sebagai pemeringkat bawaan. Dan ketika nanti kita belajar dense retrieval dan RAG, BM25 tetap menjadi baseline yang harus dikalahkan.

## P7-S21

Untuk praktik, silakan buka notebook pertemuan tujuh. Ada empat langkah: membangun inverted index dan positional index, mengimplementasikan BM25 lalu mencocokkannya dengan pustaka bm25s, mengevaluasi lima kueri uji, dan menerapkan mesin pencari pada dataset tim. Bagian terakhir menghasilkan file template relevance judgment yang akan Anda isi untuk Tugas 6.

## P7-S22

Tugas 6 dikerjakan per kelompok dan dikumpulkan sebelum UTS. Bangun mesin pencari atas dataset tim, susun sepuluh kueri uji beserta relevance judgment untuk sepuluh dokumen teratas, lalu bandingkan TF-IDF, BM25, dan BM25 dengan query expansion menggunakan P at five, MAP, dan nDCG at ten. Jelaskan juga pada kueri mana query expansion membantu dan pada kueri mana justru merugikan. Bersamaan dengan UTS, kumpulkan pula proposal proyek akhir tim Anda.

## P7-S23

Sekarang kita masuk ke Kuis 2. Kuis dikerjakan individu di Moodle, mencakup inverted index, perhitungan BM25, pengaruh parameter b, dan precision at k. Siapkan kalkulator yang punya fungsi logaritma natural. Tipsnya, tuliskan dulu N, panjang rata-rata dokumen, df, dan idf setiap kata, baru hitung skor per dokumen. Bulatkan sampai tiga angka di belakang koma.

## P7-S24

Sebagai penutup, ada empat hal yang perlu Anda ingat. Pertama, inverted index memetakan kata ke dokumen, dan positional index memungkinkan kueri frasa. Kedua, BM25 menggabungkan idf, frekuensi kata yang jenuh, dan normalisasi panjang, serta masih menjadi baseline yang kuat. Ketiga, evaluasi pencarian membutuhkan relevance judgment, dan MAP serta nDCG memperhatikan urutan. Keempat, query expansion bisa menemukan dokumen tanpa kata kueri, tetapi bisa juga menambah derau. Pertemuan berikutnya adalah UTS. Selamat belajar, terima kasih, wassalamu’alaikum warahmatullahi wabarakatuh.
