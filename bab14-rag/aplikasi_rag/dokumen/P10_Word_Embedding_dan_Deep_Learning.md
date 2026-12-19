# Naskah Kuliah P10: Word Embedding dan Deep Learning

## P10-S01

Assalamu’alaikum warahmatullahi wabarakatuh. Selamat datang di pertemuan kesepuluh. Selama ini kita mewakili teks dengan TF-IDF, di mana setiap kata adalah satu kolom yang berdiri sendiri. Hari ini kita belajar cara yang sangat berbeda: setiap kata diwakili oleh vektor angka yang menangkap maknanya. Kita juga akan memakai jaringan saraf untuk klasifikasi teks, dan di akhir pertemuan kita melihat bagaimana teknik ini dipakai dalam riset deteksi sarkasme.

## P10-S02

Setelah pertemuan ini, Anda diharapkan mampu menjelaskan hipotesis distribusional serta cara kerja Word2Vec, GloVe, dan fastText; melatih embedding dan menguji kemiripan, analogi, serta kata di luar kosakata; membangun klasifikasi dengan rata-rata embedding dan BiGRU; dan menganalisis kelebihan serta kelemahan embedding dibanding TF-IDF. Materi kita bagi tiga: embedding statis, jaringan saraf untuk teks, serta perbandingan dan riset.

## P10-S03

Perhatikan dua frasa ini: makanan lezat dan masakan enak. Bagi manusia, maknanya hampir sama. Tetapi tidak ada satu kata pun yang sama, sehingga cosine TF-IDF-nya nol. Sekarang lihat angka di kanan. Dengan rata-rata vektor Word2Vec yang dilatih dari ulasan SmSA, cosine kedua frasa ini nol koma delapan tujuh. Sebagai pembanding, makanan lezat dan pelayanan lambat hanya nol koma lima nol tujuh. Bagaimana komputer bisa tahu bahwa lezat dan enak bermakna serupa? Itulah yang kita pelajari hari ini.

## P10-S04

TF-IDF punya empat keterbatasan. Pertama, sangat jarang: di pertemuan enam, dua ribu ulasan latih menghasilkan tujuh ribu empat ratus kolom yang hampir semuanya nol. Kedua, buta sinonim: enak dan lezat adalah kolom berbeda yang sama sekali tidak berhubungan. Ketiga, kata baru atau salah ketik seperti enakk dan mantull tidak punya kolom sehingga diabaikan. Keempat, urutan kata hilang. Gagasan hari ini adalah mewakili setiap kata dengan vektor padat berukuran kecil, misalnya seratus angka, yang dipelajari dari konteksnya.

## P10-S05

Bagian pertama adalah embedding statis. Prinsipnya sederhana: makna sebuah kata dipelajari dari kata-kata di sekitarnya. Word2Vec, GloVe, dan fastText adalah tiga cara populer untuk mewujudkannya.

## P10-S06

Inilah hipotesis distribusional. Perhatikan kalimat ayam gorengnya enak dan sambalnya pedas. Jika kata enak diganti sedap, kalimatnya tetap wajar. Kata lezat juga muncul di konteks yang mirip. Kata-kata yang sering muncul di konteks serupa cenderung bermakna serupa. Ahli bahasa J. R. Firth merumuskannya pada tahun seribu sembilan ratus lima puluh tujuh: kita mengenal sebuah kata dari teman-temannya. Model embedding belajar menebak kata dari tetangganya, atau sebaliknya. Vektor yang membuat tebakan itu berhasil menjadi embedding kata.

## P10-S07

Word2Vec punya dua varian. Pada CBOW, model melihat kata-kata konteks, misalnya gorengnya, dan, sambalnya, lalu menebak kata tengahnya, yaitu enak. Pada skip-gram, arahnya dibalik: model melihat kata tengah lalu menebak kata-kata di sekitarnya. CBOW lebih cepat dan baik untuk kata yang sering muncul. Skip-gram lebih lambat, tetapi lebih baik untuk kata jarang dan korpus kecil, sehingga hari ini kita memakai skip-gram.

## P10-S08

Di Python, Word2Vec dan fastText dilatih dengan Gensim hanya dalam beberapa baris. Kita memakai seratus dimensi, jendela lima kata, kata yang muncul minimal dua kali, dan skip-gram. Data latihnya adalah sepuluh ribu tiga puluh empat teks SmSA, dengan dua ratus sembilan puluh dua ribu token. Perhatikan bahwa data validasi dan uji dari pertemuan lima dan enam sengaja dikeluarkan agar perbandingan nanti adil. Hasilnya kosakata delapan ribu dua ratus enam puluh delapan kata, dan kedua model selesai dilatih sekitar dua puluh delapan detik.

## P10-S09

Ini kata-kata yang paling mirip menurut Word2Vec. Untuk enak, muncul sedap dan ciamik. Untuk mahal, muncul kemahalan dan pricey. Untuk pelayanan, muncul ramah, servis, dan layanan. Untuk jokowi, muncul prabowo dan presiden. Semantik jelas tertangkap, padahal tidak ada yang memberi tahu model bahwa kata-kata ini berhubungan. Tetapi ada juga yang janggal, seperti endus dan tang di samping enak. Korpus kecil membuat kata yang kebetulan muncul bersama ikut masuk sebagai tetangga.

## P10-S10

Kita juga bisa mengukur kemiripan dua kata. Enak dan lezat nol koma tujuh lima sembilan, sedangkan enak dan jokowi hanya nol koma nol delapan enam. Embedding juga bisa menjawab analogi. Makan berpasangan dengan ayam, maka minum berpasangan dengan apa? Model menjawab orange, alpukat, dan susu: semuanya minuman. Namun analogi lain gagal, karena korpus dua ratus sembilan puluh dua ribu token terlalu kecil; analogi yang rapi butuh miliaran token. Perhatikan juga kotak merah: murah dan mahal justru mirip, nol koma tujuh nol lima, karena keduanya muncul di konteks yang sama. Untuk analisis sentimen, ini masalah serius.

## P10-S11

Word2Vec tidak punya vektor untuk kata yang tidak pernah dilihatnya, seperti enakk, mantull, pelayananya, atau kecewaaa. Padahal kata seperti ini sangat sering muncul di media sosial. FastText mengatasinya dengan memecah kata menjadi potongan huruf tiga sampai lima karakter. Vektor sebuah kata adalah jumlah vektor potongannya, sehingga kata baru tetap punya vektor. Hasilnya, enakk paling dekat dengan enak, dan kecewaaa paling dekat dengan kecewa. GloVe adalah alternatif lain yang dilatih dari matriks ko-okurensi kata di seluruh korpus, dan banyak tersedia dalam versi pra-latih untuk bahasa Inggris.

## P10-S12

Haruskah kita melatih embedding sendiri, atau memakai yang sudah ada? Melatih sendiri cepat dan sesuai dengan istilah domain kita, tetapi tetangganya sering janggal karena datanya kecil. Embedding pra-latih seperti fastText bahasa Indonesia dilatih dari miliaran token, sehingga sinonim dan analoginya jauh lebih baik, tetapi berkasnya besar dan istilah lokal bisa hilang. Kompromi yang sering dipakai adalah memulai dari vektor pra-latih, lalu melanjutkan pelatihan pada korpus domain. Untuk teks campuran dua bahasa, embedding dua bahasa bisa digabung, seperti pada studi kasus nanti.

## P10-S13

Bagian kedua adalah jaringan saraf untuk teks. Setelah setiap kata punya vektor, bagaimana kita mengubahnya menjadi keputusan seperti label sentimen?

## P10-S14

Ada dua cara. Cara pertama paling sederhana: rata-ratakan vektor semua kata dalam dokumen, lalu masukkan ke Logistic Regression. Cara ini cepat dan cukup kuat, tetapi urutan kata hilang. Cara kedua adalah model urutan seperti BiGRU, yang membaca kata satu per satu, dari kiri ke kanan dan dari kanan ke kiri. Model ini bisa menangkap urutan dan negasi, tetapi butuh data dan waktu lebih banyak.

## P10-S15

Ada beberapa arsitektur jaringan saraf untuk teks. CNN menggeser filter di atas dua sampai lima kata berurutan, sehingga pandai mendeteksi frasa kunci seperti tidak enak. RNN atau GRU membaca kata satu per satu sambil menyimpan memori. BiGRU memakai dua GRU dari dua arah, sehingga setiap kata melihat konteks kiri dan kanannya. Attention memberi bobot pada kata yang paling menentukan, sekaligus membantu kita melihat kata mana yang diperhatikan model. Attention inilah inti dari Transformer dan IndoBERT yang akan kita pelajari minggu depan.

## P10-S16

Ini model BiGRU yang kita bangun dengan Keras. Masukannya enam puluh token. Lapisan embedding diisi vektor fastText yang tadi kita latih, lalu BiGRU dengan enam puluh empat unit per arah, dropout nol koma tiga, dan lapisan keluaran tiga kelas. Model ini punya delapan ratus sembilan puluh satu ribu parameter. Dengan early stopping, pelatihan berhenti otomatis setelah sembilan epoch, sekitar tiga puluh enam detik di CPU.

## P10-S17

Bagian ketiga adalah perbandingan dan riset. Pertanyaannya: apakah embedding selalu lebih baik daripada TF-IDF? Agar adil, semua model diuji pada empat ratus lima puluh ulasan uji yang sama dengan pertemuan lima dan enam.

## P10-S18

Inilah hasilnya. TF-IDF dengan SVM memperoleh macro-F1 nol koma tujuh sembilan satu. Rata-rata Word2Vec dengan Logistic Regression nol koma delapan satu satu, rata-rata fastText nol koma delapan nol delapan, dan fastText dengan BiGRU nol koma delapan nol tiga. Kenaikan terbesar ada pada kelas netral, dari nol koma enam tujuh empat menjadi nol koma tujuh lima dua. Namun ingat pelajaran pertemuan enam: selisih ini paling besar nol koma nol dua, setara dengan simpangan cross-validation. Jadi kita belum boleh menyimpulkan embedding pasti lebih baik. Perlu cross-validation atau data yang lebih besar.

## P10-S19

Mari rangkum kelebihan dan kelemahannya. TF-IDF tidak mengenali sinonim dan mengabaikan kata baru, tetapi mudah dijelaskan dan sangat ringan. Rata-rata embedding mengenali sinonim, dan dengan fastText juga menangani kata baru, tetapi urutan kata hilang. BiGRU menangkap urutan dan negasi, tetapi sulit dijelaskan dan butuh komputasi lebih besar. Jadi pilihannya bukan soal mana yang paling canggih, tetapi mana yang cukup akurat, dapat dijelaskan, dan sesuai sumber daya.

## P10-S20

Embedding statis punya keterbatasan mendasar: satu kata hanya punya satu vektor. Kata bisa dalam bisa datang dan bisa ular mendapat vektor yang sama padahal maknanya berbeda. Antonim seperti murah dan mahal berdekatan. Embedding juga mewarisi bias yang ada di data pelatihannya. Jalan keluarnya adalah embedding kontekstual, di mana vektor sebuah kata dihitung ulang dari seluruh kalimatnya. Inilah gagasan Transformer dan IndoBERT di pertemuan berikutnya.

## P10-S21

Sekarang studi kasus dari riset. Perhatikan contoh ilustrasi ini: wow great banget, udah nunggu dua jam dan pesanannya salah, best service ever. Kalimat ini bercampur bahasa Indonesia dan Inggris, memakai kata positif untuk menyampaikan kekecewaan, dan banyak ejaan bebas. Embedding satu bahasa tidak mengenali separuh katanya, dan sarkasme butuh pemahaman konteks. Riset kami di ITS membangun dataset tweet sarkasme campuran Indonesia dan Inggris untuk menjawab tantangan ini.

## P10-S22

Penelitian ini berlangsung dalam dua langkah. Pada tahun dua ribu dua puluh tiga, kami mengusulkan hybrid pretrained word embedding: fastText untuk kata bahasa Indonesia dan GloVe untuk kata bahasa Inggris, lalu diklasifikasikan dengan BiGRU. Hasilnya akurasi sembilan puluh tiga koma lima tujuh persen. Pada tahun dua ribu dua puluh empat, model dikembangkan menjadi MHA-CovBi, gabungan CNN, multi-head attention, dan BiGRU, ditambah fitur pragmatik serta deteksi bahasa dan transliterasi. Akurasinya naik menjadi sembilan puluh empat koma enam persen dengan F1 sembilan puluh empat koma tiga delapan persen. Pelajarannya, untuk teks campuran bahasa, menangani dua bahasa dan konteks pragmatik sama pentingnya dengan memilih arsitektur.

## P10-S23

Untuk praktik, silakan buka notebook pertemuan sepuluh. Ada empat langkah: melatih Word2Vec dan fastText, menguji kata termirip, analogi, dan kata baru, membandingkan TF-IDF dengan rata-rata embedding, lalu melatih fastText dengan BiGRU. Kita memakai pembagian data yang sama dengan pertemuan lima dan enam agar perbandingannya adil. Hasil BiGRU bisa sedikit berbeda di setiap run, jadi catat dan bandingkan. Ada juga file Excel untuk menghitung cosine dari vektor Word2Vec yang asli.

## P10-S24

Tugas 8 dikerjakan secara individu dan dikumpulkan sebelum pertemuan sebelas. Latih Word2Vec atau fastText dan tunjukkan lima contoh kata termirip serta dua analogi. Lalu bandingkan fastText dengan BiGRU, atau rata-rata embedding, dengan TF-IDF dan SVM menggunakan macro-F1 pada data uji yang sama. Bobot terbesar ada pada analisis, jadi dukung kesimpulan Anda dengan contoh kata baru, bahasa gaul, atau campuran bahasa dari dataset Anda.

## P10-S25

Sebagai penutup, ada empat hal yang perlu Anda ingat. Pertama, embedding mewakili kata dengan vektor padat yang dipelajari dari konteksnya. Kedua, fastText memakai potongan kata sehingga kata baru dan salah ketik tetap punya vektor. Ketiga, rata-rata embedding dan BiGRU bisa menyaingi TF-IDF, terutama untuk kelas netral, tetapi selisihnya perlu diuji dengan cermat. Keempat, satu kata satu vektor membuat polisemi dan antonim tetap menjadi masalah, dan itulah alasan kita belajar embedding kontekstual. Pertemuan berikutnya kita membahas Transformer dan IndoBERT. Terima kasih, wassalamu’alaikum warahmatullahi wabarakatuh.
