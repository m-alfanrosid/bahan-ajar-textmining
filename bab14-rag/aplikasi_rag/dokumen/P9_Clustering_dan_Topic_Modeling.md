# Naskah Kuliah P9: Clustering dan Topic Modeling

## P9-S01

Assalamu’alaikum warahmatullahi wabarakatuh. Selamat datang di pertemuan kesembilan, pertemuan pertama setelah UTS. Sejauh ini kita selalu bekerja dengan data berlabel: ada jawaban benar, dan model belajar menirunya. Hari ini kita menghadapi situasi yang jauh lebih sering terjadi di dunia nyata, yaitu teks dalam jumlah besar tanpa label sama sekali. Kita akan belajar dua teknik untuk memahaminya: clustering dan topic modeling.

## P9-S02

Setelah pertemuan ini, Anda diharapkan mampu menerapkan K-Means dan hierarchical clustering pada dokumen, memilih jumlah klaster atau topik dengan elbow, silhouette, dan coherence, membangun dan menafsirkan model topik LDA, serta merumuskan permasalahan dari klaster dan topik yang ditemukan. Materi kita bagi tiga: clustering, topic modeling, dan bagaimana mengubah topik menjadi rumusan masalah.

## P9-S03

Bayangkan Anda menerima sepuluh ribu sembilan ratus tiga puluh tiga ulasan dan komentar. Tidak ada label, tidak ada daftar topik. Lalu atasan bertanya: apa saja yang dibicarakan orang, dan masalah apa yang perlu kita tangani? Jika Anda membaca satu teks dalam dua puluh detik, Anda butuh sekitar enam puluh satu jam. Dengan clustering dan topic modeling, gambaran awalnya bisa diperoleh dalam sekitar dua menit. Data yang kita pakai adalah ulasan dan komentar SmSA, tetapi labelnya sengaja tidak kita gunakan.

## P9-S04

Mari bedakan dulu dua cara belajar. Klasifikasi di pertemuan lima adalah pembelajaran terawasi: ada label dari anotator, dan pertanyaannya adalah teks ini masuk kelas apa. Clustering dan topic modeling adalah pembelajaran tak terawasi: hanya ada teks, dan pertanyaannya adalah kelompok apa saja yang ada di data ini. Hasilnya harus kita beri nama sendiri, dan evaluasinya tidak bisa memakai accuracy karena tidak ada jawaban benar. Keduanya saling melengkapi: hasil clustering sering menjadi bahan untuk menyusun skema label klasifikasi.

## P9-S05

Ini alur kerja kita hari ini. Teks dipra-proses dengan daftar stopword yang diperluas, diubah menjadi TF-IDF dengan tiga ribu sembilan ratus delapan term, lalu diringkas dengan LSA menjadi seratus dimensi. Setelah itu kita jalankan K-Means atau LDA, lalu menafsirkan hasilnya. Ada tiga keputusan penting. Pertama, stopword perlu diperluas dengan kata umum seperti sama, jadi, dan kalau; tanpa itu semua klaster dikuasai kata yang sama. Kedua, kata yang terlalu langka dan terlalu umum dibuang dengan min df dan max df. Ketiga, LSA meringkas ribuan kolom menjadi seratus dimensi agar jarak antardokumen lebih bermakna.

## P9-S06

Bagian pertama adalah clustering. Idenya sederhana: dokumen yang mirip dikumpulkan bersama. Algoritma yang paling banyak dipakai adalah K-Means, yang mencari k titik pusat, lalu setiap dokumen ikut pusat terdekatnya.

## P9-S07

K-Means bekerja dalam empat langkah. Pertama, tentukan jumlah klaster k. Kedua, pilih k titik pusat awal yang disebut centroid. Ketiga, setiap dokumen dimasukkan ke centroid terdekat. Keempat, setiap centroid dipindahkan ke rata-rata anggotanya. Langkah tiga dan empat diulang sampai tidak ada dokumen yang berpindah. Di sebelah kanan adalah contoh delapan ulasan dengan dua fitur, skor kata makanan dan skor kata layanan. Setelah tiga iterasi, terbentuk dua kelompok: ulasan tentang makanan dan ulasan tentang layanan. Perhitungan lengkapnya ada di file Excel K-Means.

## P9-S08

Seberapa dekat dua dokumen? K-Means memakai jarak Euclidean, yaitu akar dari jumlah kuadrat selisih setiap dimensi. Masalahnya, jarak ini sensitif terhadap panjang dokumen. Di pertemuan empat kita belajar cosine similarity, yang mengukur arah vektor, bukan panjangnya. Ada trik yang menghubungkan keduanya: jika semua vektor dinormalisasi panjangnya menjadi satu, kuadrat jarak Euclidean sama dengan dua kali satu dikurangi cosine. Artinya, K-Means pada vektor ternormalisasi setara dengan mengelompokkan berdasarkan cosine. Itulah alasan kita memakai Normalizer setelah LSA.

## P9-S09

Sekarang pertanyaan tersulit: berapa nilai k? Cara pertama adalah metode elbow. Kita hitung inertia, yaitu jumlah kuadrat jarak setiap dokumen ke centroidnya, untuk berbagai nilai k. Inertia selalu turun jika k ditambah, jadi kita mencari titik siku ketika penurunannya mulai melandai. Pada data kita, inertia turun hampir rata dari sembilan ribu tujuh ratus enam puluh tujuh menjadi delapan ribu delapan ratus enam puluh satu. Tidak ada siku yang jelas. Ini sangat umum pada data teks, sehingga kita butuh ukuran lain.

## P9-S10

Cara kedua adalah silhouette. Untuk setiap dokumen, a adalah rata-rata jaraknya ke anggota klaster sendiri, dan b adalah rata-rata jaraknya ke klaster terdekat lainnya. Silhouette sama dengan b dikurangi a, dibagi nilai terbesar di antara keduanya. Nilai mendekati satu berarti dokumen sangat pas di klasternya, sedangkan nol berarti di perbatasan. Pada data kita, semua nilainya kecil, antara nol koma nol dua tujuh dan nol koma nol empat lima. Ini wajar untuk teks pendek yang topiknya saling bersinggungan. Kita memilih k sama dengan tujuh karena merupakan puncak lokal dan klasternya paling mudah dinamai. Metrik membantu, tetapi keputusan akhirnya tetap memperhatikan makna.

## P9-S11

Inilah hasil K-Means dengan tujuh klaster. Klaster terbesar berisi kata beli, pakai, marah, indosat, dan kecewa, sehingga kita namai belanja dan layanan operator. Ada klaster tempat makan dan wisata, menu ayam dan nasi, rasa dan harga, serta tiga klaster politik dan agama. Perhatikan baik-baik: nama-nama ini tidak keluar dari algoritma. Algoritma hanya memberi nomor klaster dan kata teratas di centroid. Kitalah yang menamainya, setelah membaca kata teratas dan beberapa contoh dokumen.

## P9-S12

Agar lebih mudah dibayangkan, ini dua ribu lima ratus teks yang diproyeksikan ke dua dimensi. Setiap titik adalah satu teks, dan warnanya menunjukkan klaster. Klaster kuliner di sebelah kanan terpisah cukup jelas dari klaster politik dan agama di sebelah kiri. Klaster belanja dan operator berada di tengah. Namun hati-hati: seratus dimensi dipadatkan menjadi dua, sehingga titik yang tampak bertumpuk di gambar belum tentu bertumpuk di ruang aslinya.

## P9-S13

Selain K-Means, ada hierarchical clustering. Versi agglomerative dimulai dengan setiap dokumen sebagai klaster sendiri, lalu dua klaster terdekat digabung, berulang sampai tersisa satu. Hasilnya digambar sebagai dendrogram. Ini dendrogram untuk delapan ulasan yang sama dengan contoh K-Means, memakai linkage Ward. Ulasan satu dan dua digabung paling awal pada tinggi nol koma satu empat satu. Jika dipotong di garis merah, kita mendapat dua klaster. Perhatikan ulasan delapan: Ward memasukkannya ke kelompok kiri, sedangkan K-Means memasukkannya ke kanan. Titik di perbatasan bisa berbeda hasilnya bergantung metode. Hierarchical clustering cocok untuk data kecil ketika k belum diketahui.

## P9-S14

Bagian kedua adalah topic modeling. Kelemahan K-Means adalah setiap dokumen hanya boleh masuk satu klaster, padahal satu ulasan bisa membahas makanan sekaligus harga dan lokasi. LDA memodelkan dokumen sebagai campuran topik, dan topik sebagai campuran kata.

## P9-S15

Ambil contoh ulasan tentang warung tahu di Bandung ini. LDA tidak memaksanya masuk satu topik. Ulasan ini empat puluh sembilan persen topik restoran dan menu Sunda, tiga puluh persen topik jajanan Bandung, dan sisanya topik lain. Itulah distribusi topik per dokumen. Di sisi lain, setiap topik adalah distribusi kata. Topik restoran dan menu Sunda, misalnya, didominasi kata makanan, menu, restoran, rasa, dan sunda. Dua distribusi inilah yang dipelajari LDA dari data, tanpa label apa pun.

## P9-S16

Di Python, LDA biasanya dibuat dengan pustaka Gensim. Langkahnya: buat Dictionary dari token, buang kata yang terlalu langka atau terlalu umum dengan filter extremes, ubah setiap dokumen menjadi bag of words, lalu latih LdaModel. Perhatikan bahwa LDA memakai hitungan kata, bukan TF-IDF. Parameter passes menentukan berapa kali seluruh korpus dibaca, dan alpha serta eta auto berarti kerapatan topik dipelajari dari data. Terakhir, CoherenceModel menghitung kualitas topik.

## P9-S17

Bagaimana memilih jumlah topik? Kita memakai topic coherence c v, yang mengukur seberapa sering kata-kata teratas sebuah topik muncul berdekatan di korpus. Makin tinggi nilainya, makin mudah topik dimaknai. Kita mencoba tiga sampai sepuluh topik. Nilai tertinggi ada pada sepuluh topik, nol koma lima lima empat, disusul tiga topik, nol koma lima empat lima. Tiga topik terlalu kasar untuk menemukan masalah, sehingga kita memilih sepuluh.

## P9-S18

Ini sepuluh topik hasil LDA beserta coherence masing-masing. Sebagian besar mudah dinamai, misalnya keluhan operator, menu ayam dan sambal, pemandangan malam, serta lokasi dan parkir. Namun lihat baris merah. Topik empat mencampur kata martabak, tahun, anak, dan keju, sehingga coherence-nya rendah dan sulit dinamai. Topik yang tidak bermakna seperti ini wajar muncul. Tugas kita adalah melaporkannya dengan jujur, bukan memaksakan nama.

## P9-S19

Jadi kapan memakai K-Means dan kapan LDA? K-Means memberi keanggotaan keras, satu dokumen satu klaster, memakai TF-IDF, dan dipilih dengan elbow serta silhouette. Cocok untuk dokumen pendek atau deduplikasi. LDA memberi keanggotaan lunak, memakai bag of words, dan dipilih dengan coherence. Cocok untuk dokumen yang lebih panjang dan eksplorasi tema. Di pertemuan dua belas, kita akan mengenal BERTopic, yang menggabungkan embedding kalimat dan clustering, dan sering memberi topik yang lebih koheren pada teks pendek.

## P9-S20

Bagian ketiga adalah yang terpenting. Klaster baru berguna jika menjawab pertanyaan lalu apa. Caranya, gabungkan klaster dengan informasi lain, misalnya sentimen, waktu, atau lokasi, untuk menemukan masalah yang perlu ditangani.

## P9-S21

Di sini kita menggabungkan klaster dengan label sentimen SmSA. Ingat, label ini hanya dipakai untuk menafsirkan, bukan untuk membentuk klaster. Hasilnya menarik. Klaster agama dan ormas delapan puluh lima koma dua persen negatif. Klaster belanja dan layanan operator berisi dua ribu delapan ratus dua puluh satu teks, lima puluh tiga koma enam persen negatif, dengan kata kunci marah dan kecewa. Sementara klaster kuliner hampir selalu positif. Dari sini kita bisa merumuskan masalah yang spesifik dan berbasis data, seperti tiga contoh di sebelah kanan.

## P9-S22

Sekarang studi kasus kelompok. Setiap kelompok memetakan tema pada dataset timnya, misalnya aduan publik atau berita. Jalankan K-Means dan LDA tanpa label, tentukan jumlah klaster dan topik dengan metrik lalu periksa maknanya, beri nama setiap topik dengan dua contoh dokumen, dan rumuskan tiga masalah untuk pemangku kepentingan. Diskusikan juga: topik mana yang paling banyak dibicarakan dan paling banyak keluhan, adakah topik yang tidak bermakna dan apa penyebabnya, serta apakah topik yang ditemukan cocok dengan skema label tim Anda di pertemuan tiga.

## P9-S23

Untuk praktik, silakan buka notebook pertemuan sembilan. Ada empat langkah: menyiapkan data dengan pra-pemrosesan, TF-IDF, dan LSA; menjalankan K-Means dengan elbow dan silhouette; melatih LDA dan membandingkan coherence; lalu menafsirkan hasilnya. Notebook memakai dataset tim jika diunggah, atau ulasan SmSA. Bagian LDA melatih delapan model, jadi butuh sekitar dua menit. Untuk melihat hitungan K-Means secara manual, buka file Excel pendamping.

## P9-S24

Tugas 7 dikerjakan per kelompok dan dikumpulkan sebelum pertemuan sepuluh. Terapkan K-Means dan LDA pada dataset tim tanpa label, pilih jumlah klaster dan topik berdasarkan silhouette dan coherence, beri nama setiap topik dengan contoh dokumen, lalu rumuskan tiga permasalahan untuk pemangku kepentingan. Bobot terbesar ada pada rumusan permasalahan, jadi pastikan rumusan Anda spesifik, berbasis data, dan dapat ditindaklanjuti.

## P9-S25

Sebagai penutup, ada empat hal yang perlu Anda ingat. Pertama, clustering dan topic modeling menemukan pola pada teks tanpa label. Kedua, pilih k dengan elbow dan silhouette, tetapi karena nilainya kecil pada teks, periksa juga maknanya. Ketiga, LDA memandang dokumen sebagai campuran topik, dan jumlah topik dipilih dengan coherence. Keempat, nama topik dan rumusan masalah adalah tugas manusia, bukan algoritma. Pertemuan berikutnya kita belajar word embedding dan deep learning untuk teks. Terima kasih, wassalamu’alaikum warahmatullahi wabarakatuh.
