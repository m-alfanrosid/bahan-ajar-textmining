# Naskah Kuliah P6: Evaluasi Model dan Analisis Sentimen

## P6-S01

Assalamu’alaikum warahmatullahi wabarakatuh. Selamat datang di pertemuan keenam. Minggu lalu kita melatih tiga model klasifikasi. Hari ini kita belajar membaca hasilnya dengan jujur: apa arti setiap angka, kapan angka itu menyesatkan, dan bagaimana mencari tahu mengapa model salah. Pertemuan ini juga berbentuk studi kasus, jadi siapkan model terbaik dari Tugas 5A Anda.

## P6-S02

Setelah pertemuan ini, Anda diharapkan mampu membaca confusion matrix dan menghitung precision, recall, F1, serta macro-F1; memilih metrik yang tepat untuk data tidak seimbang; menilai model secara andal dengan cross-validation dan data uji; serta menganalisis kesalahan prediksi dan dampak pra-pemrosesan. Materi kita bagi tiga: metrik, evaluasi yang andal, dan analisis.

## P6-S03

Kita mulai dari pertanyaan yang kita simpan minggu lalu. Naive Bayes pada empat ratus empat puluh sembilan ulasan validasi memperoleh accuracy tujuh puluh empat koma empat persen. Tetapi macro-F1-nya hanya nol koma lima satu dua. Model yang sama, data yang sama, dua angka yang sangat berbeda. Mana yang menggambarkan kinerja sebenarnya? Coba pikirkan sebentar sebelum kita membuka confusion matrix-nya.

## P6-S04

Inilah confusion matrix Naive Bayes. Baris adalah kelas sebenarnya, kolom adalah tebakan model, dan diagonal hijau adalah tebakan yang benar. Perhatikan baris netral. Dari empat puluh delapan ulasan netral, hanya satu yang ditebak netral. Dua puluh dua dianggap negatif dan dua puluh lima dianggap positif. Lalu mengapa accuracy tetap tinggi? Karena ulasan positif adalah lima puluh delapan persen data, dan hampir semuanya ditebak benar. Kegagalan pada kelas kecil tertutupi oleh keberhasilan pada kelas besar.

## P6-S05

Untuk melihat kinerja per kelas, kita memakai precision dan recall. Precision menjawab: dari semua yang ditebak kelas ini, berapa yang benar? Recall menjawab: dari semua yang sebenarnya kelas ini, berapa yang berhasil ditemukan? Mana yang lebih penting bergantung pada kasusnya. Pada filter spam, precision penting, karena email penting yang masuk folder spam sangat merugikan. Pada deteksi keluhan atau hoaks, recall penting, karena satu kasus yang lolos bisa berdampak besar.

## P6-S06

F1 menggabungkan keduanya dengan rata-rata harmonik, sehingga F1 hanya tinggi jika precision dan recall sama-sama tinggi. Lihat kelas netral. Precision-nya satu, terlihat sempurna, karena satu-satunya tebakan netral memang benar. Tetapi recall-nya hanya nol koma nol dua satu. F1-nya dua kali satu kali nol koma nol dua satu, dibagi satu koma nol dua satu, hasilnya nol koma nol empat satu. Pelajarannya: precision tinggi tidak berarti apa-apa jika model hampir tidak pernah menebak kelas itu.

## P6-S07

Sekarang kita bisa menjawab pertanyaan tadi. Accuracy menghitung semua tebakan benar dibagi total data, sehingga didominasi kelas besar. Macro-F1 merata-ratakan F1 semua kelas dengan bobot sama, sehingga kelas kecil ikut menentukan. Weighted-F1 dibobot jumlah data, sehingga kembali didominasi kelas besar. Sebagai pembanding, model bodoh yang selalu menebak positif tetap meraih accuracy lima puluh tujuh koma sembilan persen, padahal tidak belajar apa pun. Macro-F1-nya hanya nol koma dua empat empat. Karena itu, untuk data yang tidak seimbang, kelas ini memakai macro-F1 sebagai metrik utama.

## P6-S08

Kita masuk ke bagian kedua. Satu pembagian data bisa saja beruntung. Skor yang andal membutuhkan pengulangan, penyetelan parameter yang adil, dan data uji yang hanya disentuh sekali.

## P6-S09

Cross-validation melatih dan menguji model beberapa kali. Pada lima-fold cross-validation, data latih dibagi lima bagian. Setiap putaran, satu bagian menjadi data uji dan empat bagian lainnya menjadi data latih. Pada SVM linear, skor lima putaran berkisar dari nol koma tujuh empat dua sampai nol koma delapan nol tiga, dengan rata-rata nol koma tujuh delapan dua dan simpangan nol koma nol dua tiga. Bayangkan jika kita hanya melaporkan satu putaran yang paling bagus. Karena itu, laporkan rata-rata dan simpangannya, bukan satu angka terbaik.

## P6-S10

Untuk mencari parameter terbaik secara adil, kita memakai GridSearchCV. Kita tentukan kombinasi yang ingin dicoba, misalnya nilai C dan jenis n-gram, lalu setiap kombinasi dinilai dengan cross-validation. Perhatikan penamaan parameternya: nama langkah di Pipeline, dua garis bawah, lalu nama parameter, misalnya clf__C. Hasilnya, C sama dengan satu dengan unigram dan bigram, macro-F1 nol koma tujuh sembilan sembilan. Ingat, penyetelan hanya memakai data latih atau validasi. Data uji tidak boleh ikut memilih parameter.

## P6-S11

Bagaimana mengatasi kelas kecil seperti netral? Cara paling sederhana adalah class weight balanced, yang memberi hukuman lebih berat untuk kesalahan pada kelas kecil saat pelatihan. Pada SVM, F1 kelas netral naik dari nol koma lima sembilan tiga menjadi nol koma enam enam tujuh, dan macro-F1 naik dari nol koma tujuh lima satu menjadi nol koma tujuh tujuh enam. Pilihan lain adalah oversampling kelas kecil, tetapi lakukan hanya pada data latih setelah data dibagi. Dan sering kali cara paling efektif justru memperbaiki pedoman anotasi dan menambah contoh berlabel untuk kelas kecil.

## P6-S12

Setelah model dan parameter terpilih, barulah kita membuka data uji, sekali saja. Model terbaik kita, SVM linear dengan class weight balanced, memperoleh accuracy nol koma delapan empat empat dan macro-F1 nol koma tujuh sembilan satu pada empat ratus lima puluh ulasan uji. Kelas netral masih yang terlemah, dengan F1 nol koma enam tujuh empat, tetapi jauh lebih baik daripada Naive Bayes tadi. Angka inilah yang dilaporkan. Jika setelah ini model diubah lagi berdasarkan hasil uji, data uji sudah terpakai dan tidak lagi netral.

## P6-S13

Bagian ketiga adalah analisis. Angka memberi tahu seberapa salah model kita. Analisis memberi tahu mengapa model salah, dan dari situlah kita tahu apa yang harus diperbaiki.

## P6-S14

Sebelum masuk ke analisis kesalahan, kita kenali dua pendekatan analisis sentimen. Pendekatan berbasis leksikon menjumlahkan skor kata dari kamus sentimen, misalnya InSet untuk bahasa Indonesia. Pendekatan ini tidak butuh data berlabel dan mudah dijelaskan, tetapi lemah pada sarkasme, negasi, dan kata baru. Pendekatan machine learning, seperti yang kita pakai, belajar dari data berlabel sehingga lebih akurat dan menyesuaikan domain, tetapi membutuhkan anotasi dan bisa belajar jalan pintas. Leksikon cocok untuk eksplorasi awal; untuk riset, bandingkan dengan model terlatih.

## P6-S15

Satu pengembangan yang menarik adalah aspect-based sentiment analysis. Perhatikan ulasan ini: kameranya bagus, tapi baterainya boros dan pengirimannya lama. Analisis tingkat dokumen akan memaksa satu label untuk seluruh ulasan. ABSA memisahkan sentimen per aspek: kamera positif, baterai negatif, pengiriman negatif. Bagi pemilik produk, hasil seperti ini jauh lebih berguna. Ini bisa menjadi ide pengembangan proyek akhir Anda.

## P6-S16

Sekarang analisis kesalahan. Ini beberapa ulasan nyata dari data validasi yang salah ditebak. Tidak bahagia dilabeli negatif tetapi ditebak positif; negasinya tidak tertangkap. Dia yang bahagia aku yang cemburu juga ditebak positif, karena kata bahagia mendominasi. Terhibur, satu kata yang jarang muncul, justru ditebak negatif. Bukalapak itu freeongkir memakai bahasa gaul dan nama merek. Dan contoh terakhir sebenarnya bisa diperdebatkan labelnya. Langkahnya: ambil dua puluh kesalahan, beri kategori penyebab, hitung kategori terbanyak, lalu perbaiki di sumbernya, entah di pedoman, normalisasi, n-gram, atau modelnya.

## P6-S17

Ingat tabel ablasi di pertemuan dua? Hari ini kolom macro-F1-nya kita lengkapi. Pada sampel SmSA, stopword removal yang ikut membuang kata negasi menurunkan macro-F1 menjadi nol koma tujuh lima enam. Ketika negasi dipertahankan, skornya naik menjadi nol koma tujuh enam lima. Stemming memangkas kosakata sekitar dua puluh enam persen, tetapi tidak menaikkan skor dibanding tanpa pra-pemrosesan tambahan. Perhatikan juga bahwa selisih-selisih ini lebih kecil dari simpangan cross-validation tadi, nol koma nol dua tiga. Jadi jangan buru-buru menyimpulkan satu tahap pasti lebih baik. Pra-pemrosesan adalah keputusan yang harus dibuktikan dengan data.

## P6-S18

Sekarang giliran Anda dalam studi kasus. Setiap kelompok memakai model terbaik dari Tugas 5A pada dataset timnya, lalu menjawab empat pertanyaan. Kelas mana yang paling sering salah dan tertukar dengan kelas apa? Metrik apa yang paling penting bagi pengguna sistem ini? Apa tiga penyebab kesalahan terbanyak dari dua puluh contoh? Dan tahap pra-pemrosesan mana yang membantu atau justru merugikan? Di akhir pertemuan, setiap kelompok mempresentasikan temuannya selama lima menit.

## P6-S19

Untuk praktik, silakan buka notebook pertemuan enam. Ada empat langkah: menghitung metrik dengan confusion matrix dan classification report, melakukan cross-validation dan GridSearchCV, mencoba class weight balanced, lalu menganalisis kesalahan dan melengkapi tabel ablasi. Notebook akan memakai model dan file split dari Tugas 5A jika tersedia. Ada juga file Excel pendamping untuk menghitung metrik secara manual dari confusion matrix.

## P6-S20

Tugas 5B dikerjakan per kelompok dan dikumpulkan sebelum pertemuan tujuh. Isinya empat bagian: evaluasi tiga model lengkap dengan confusion matrix dan metrik per kelas, melengkapi tabel ablasi, menganalisis dua puluh kesalahan prediksi, dan presentasi singkat tentang kelebihan dan kelemahan setiap model. Yang dinilai bukan seberapa tinggi skor Anda, tetapi seberapa tajam analisis Anda.

## P6-S21

Sebagai penutup, ada tiga hal yang perlu Anda ingat. Pertama, accuracy bisa menyesatkan pada data tidak seimbang; laporkan precision, recall, dan F1 per kelas, serta macro-F1. Kedua, gunakan cross-validation untuk penyetelan dan sentuh data uji hanya sekali. Ketiga, analisis kesalahan dan uji ablasi menjelaskan mengapa model salah dan apa yang perlu diperbaiki. Pertemuan berikutnya kita membangun mesin pencari dengan inverted index dan BM25, dan di akhir pertemuan ada Kuis 2. Terima kasih, wassalamu’alaikum warahmatullahi wabarakatuh.
