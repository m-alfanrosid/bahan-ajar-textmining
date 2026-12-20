# Naskah Kuliah P12: Pencarian Semantik dan BERTopic

## P12-S01

Assalamu’alaikum warahmatullahi wabarakatuh. Selamat datang di pertemuan kedua belas. Di pertemuan tujuh kita membangun mesin pencari dengan BM25 yang mencocokkan kata. Hari ini kita menambahkan kemampuan baru: mencari berdasarkan makna. Kita akan belajar embedding kalimat, indeks vektor, hybrid search yang menggabungkan keduanya, dan BERTopic sebagai versi modern topic modeling.

## P12-S02

Setelah pertemuan ini, Anda diharapkan mampu membuat embedding kalimat dan indeks vektor, membangun pencarian semantik dan hybrid search, mengevaluasinya kembali dengan P@k, MAP, dan nDCG, serta menerapkan BERTopic dan membandingkannya dengan LDA. Materi kita bagi tiga: embedding kalimat, semantic dan hybrid search, lalu BERTopic.

## P12-S03

Mari kembali ke tiga puluh aduan warga di pertemuan tujuh. Untuk kueri lampu jalan mati, aduan A08 berbunyi penerangan jalan umum padam total, dan A10 berbunyi PJU di gang Mawar tidak menyala. Keduanya relevan. Di pertemuan tujuh, BM25 baru menemukannya setelah kita menulis kamus sinonim sendiri. Hari ini pertanyaannya: bisakah mesin pencari memahami bahwa padam dan tidak menyala sama dengan mati, tanpa kamus?

## P12-S04

Ada dua cara mengukur relevansi dengan model bahasa. Bi-encoder mengubah kueri dan dokumen menjadi vektor secara terpisah, lalu membandingkannya dengan cosine. Karena vektor dokumen cukup dihitung sekali dan disimpan, cara ini sangat cepat. Cross-encoder membaca kueri dan dokumen bersama-sama lalu memberi skor relevansi. Hasilnya lebih akurat, tetapi harus dihitung untuk setiap pasangan, sehingga hanya dipakai untuk mengurutkan ulang sepuluh sampai lima puluh kandidat teratas.

## P12-S05

Bagian pertama adalah embedding kalimat. Idenya: satu kalimat diwakili satu vektor yang bermakna, dan kueri serta dokumen ditempatkan di ruang vektor yang sama.

## P12-S06

Dengan pustaka sentence-transformers, cukup beberapa baris. Model paraphrase multilingual MiniLM menghasilkan vektor tiga ratus delapan puluh empat dimensi dan mendukung lebih dari lima puluh bahasa, termasuk bahasa Indonesia. Bedanya dengan pertemuan sepuluh, ini bukan rata-rata vektor kata. Model Transformer ini dilatih khusus agar kalimat yang bermakna sama berdekatan. Notebook memakai MiniLM, yang membutuhkan akses Hugging Face, ditambah cadangan fastText yang bisa dijalankan di mana saja.

## P12-S07

Jika dokumennya jutaan, membandingkan kueri dengan semua vektor menjadi lambat. Di sinilah vector index berperan. Indeks flat membandingkan dengan semua vektor dan cocok di bawah seratus ribu dokumen. IVF mengelompokkan vektor lalu mencari di klaster terdekat, sedangkan HNSW memakai graf tetangga berlapis yang cepat dan akurat. FAISS dari Meta sangat cepat, sedangkan Chroma menyimpan teks, vektor, dan metadata sekaligus. Chroma akan kita pakai lagi untuk RAG.

## P12-S08

Bagian kedua adalah semantic dan hybrid search. BM25 kuat untuk kata kunci yang tepat, sedangkan pencarian dense kuat untuk sinonim. Pertanyaannya, mengapa tidak menggabungkan keduanya?

## P12-S09

Ini hasil pencarian dense pada lima kueri uji dari pertemuan tujuh. Karena akses Hugging Face di lingkungan saya terbatas, dense di sini memakai rata-rata vektor fastText yang dilatih pada ulasan SmSA dan tiga puluh aduan. Dense menang jelas pada kueri sinonim: lampu jalan mati naik dari nol koma enam dua lima menjadi nol koma tujuh nol tiga, dan air PDAM tidak mengalir mencapai satu. Tetapi pada sampah menumpuk, dense turun menjadi nol koma tiga sembilan satu, karena kata sampah menarik aduan saluran tersumbat sampah dan membakar sampah. Mirip topik, tetapi bukan yang dicari.

## P12-S10

Bagaimana menggabungkan dua daftar peringkat? Cara paling sederhana dan kuat adalah reciprocal rank fusion. Setiap dokumen mendapat satu per k ditambah peringkatnya dari setiap daftar, lalu dijumlahkan, dengan k biasanya enam puluh. A04 berada di peringkat satu pada kedua daftar, sehingga skornya satu per enam puluh satu ditambah satu per enam puluh satu, yaitu nol koma nol tiga dua delapan. Kelebihannya, RRF hanya memakai peringkat, sehingga skor BM25 dan cosine yang skalanya berbeda tidak perlu disetarakan. Alternatifnya adalah fusi berbobot setelah normalisasi, yang bisa Anda coba di Excel.

## P12-S11

Sekarang hasil keseluruhannya. MAP BM25 nol koma tujuh satu empat, dense nol koma enam delapan delapan, dan hybrid RRF nol koma tujuh empat lima. Jadi dense sendiri belum mengalahkan BM25, tetapi gabungannya justru yang terbaik, karena keduanya salah pada kueri yang berbeda. Ingat, koleksinya hanya tiga puluh dokumen dan lima kueri, sehingga selisih kecil belum tentu bermakna. Ujilah pada dataset tim Anda di Tugas 10.

## P12-S12

Dalam sistem nyata, pencarian sering dibuat dua tahap. Tahap pertama mengejar recall: hybrid search mengambil lima puluh kandidat dengan cepat dari jutaan dokumen. Tahap kedua mengejar precision: cross-encoder membaca kueri dan setiap kandidat bersama-sama, lalu mengurutkan ulang. Hasilnya lebih akurat, tetapi biaya per kueri naik sekitar lima puluh kali.

## P12-S13

Lalu kapan memakai yang mana? BM25 unggul untuk kata kunci tepat seperti kode, nama, nomor pasal, atau NIM. Dense unggul untuk sinonim dan parafrasa, tetapi lemah pada kata langka dan butuh model. Hybrid adalah titik awal yang paling aman, dan re-ranking ditambahkan jika ketepatan sepuluh hasil teratas paling penting. Untuk RAG di pertemuan empat belas, susunan hybrid ditambah re-ranker adalah yang paling sering dipakai, karena jawaban LLM hanya sebaik dokumen yang ditemukannya.

## P12-S14

Bagian ketiga adalah BERTopic, yaitu topic modeling dengan embedding. Prinsipnya: ubah dokumen menjadi vektor, kurangi dimensinya, kelompokkan, lalu cari kata khas setiap kelompok.

## P12-S15

BERTopic terdiri dari lima langkah modular. Pertama, embedding dengan sentence-transformers. Kedua, UMAP mengurangi dimensi menjadi lima. Ketiga, HDBSCAN membentuk klaster dan menandai dokumen yang tidak masuk klaster mana pun sebagai outlier minus satu. Keempat, c-TF-IDF mencari kata khas setiap klaster. Semua dokumen satu klaster digabung menjadi satu dokumen kelas, lalu kata yang sering di satu klaster tetapi jarang di klaster lain menjadi ciri topik. Kelima, topik bisa diberi nama, bahkan dengan bantuan LLM.

## P12-S16

Kita mencoba BERTopic pada sepuluh ribu sembilan ratus tiga puluh tiga teks SmSA dengan embedding fastText. Dengan HDBSCAN, hasilnya hanya dua topik: satu besar tentang makanan dan tempat, satu lagi tentang politik dan operator seluler. Rata-rata vektor kata terlalu mirip satu sama lain, sehingga HDBSCAN tidak menemukan kelompok yang terpisah. Ketika HDBSCAN diganti K-Means sepuluh klaster, kita mendapat sepuluh topik dengan coherence nol koma enam dua satu, di atas LDA di pertemuan sembilan, nol koma lima lima empat. Pelajarannya, kualitas embedding sangat menentukan. Embedding kalimat seperti MiniLM biasanya memisahkan klaster jauh lebih baik.

## P12-S17

Jadi kapan memakai LDA dan kapan BERTopic? LDA memakai bag of words, memberi campuran topik per dokumen, dan jumlah topiknya ditentukan di awal. BERTopic memakai embedding, memberi satu topik per dokumen ditambah outlier, dan jumlah topiknya bisa otomatis. Untuk teks pendek seperti ulasan dan komentar, BERTopic umumnya lebih koheren, tetapi butuh model embedding. Satu hal lagi: coherence keduanya dihitung dengan kamus yang sedikit berbeda, jadi tetap gunakan penilaian manusia saat menamai topik.

## P12-S18

Untuk praktik, buka notebook pertemuan dua belas. Ada empat langkah: membuat embedding dengan MiniLM atau fastText cadangan, membangun indeks FAISS, mencoba hybrid search dengan RRF dan re-ranking, lalu menjalankan BERTopic pada dataset tim dan membandingkannya dengan LDA. Koleksi tiga puluh aduan dan penilaian relevansinya kita pakai lagi agar hasilnya bisa dibandingkan langsung. Ada juga Excel untuk menghitung RRF secara manual.

## P12-S19

Tugas 10 dikerjakan per kelompok dan dikumpulkan sebelum pertemuan tiga belas. Tambahkan pencarian semantik dan hybrid search ke mesin pencari Tugas 6, evaluasi dengan P at five, MAP, dan nDCG pada sepuluh kueri yang sama, lalu analisis kueri mana yang membaik dan mana yang memburuk. Pakai relevance judgment dari Tugas 6. Jika ada dokumen baru di sepuluh teratas yang belum dinilai, nilai juga dan catat di laporan.

## P12-S20

Sebagai penutup, ada empat hal yang perlu Anda ingat. Pertama, bi-encoder mengubah kueri dan dokumen menjadi vektor, dan vector index mencarinya dengan cepat. Kedua, dense unggul pada sinonim, BM25 pada kata kunci tepat, dan RRF menggabungkan keduanya. Ketiga, pada tiga puluh aduan, MAP BM25 nol koma tujuh satu empat, dense nol koma enam delapan delapan, dan hybrid nol koma tujuh empat lima. Keempat, BERTopic menggabungkan embedding, UMAP, klaster, dan c-TF-IDF, dan kualitas embedding sangat menentukan hasilnya. Pertemuan berikutnya kita membahas LLM, prompting, dan peringkasan teks. Terima kasih, wassalamu’alaikum warahmatullahi wabarakatuh.
