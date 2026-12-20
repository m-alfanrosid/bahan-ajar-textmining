# Naskah Kuliah P11: IndoBERT dan Named Entity Recognition

## P11-S01

Assalamu’alaikum warahmatullahi wabarakatuh. Selamat datang di pertemuan kesebelas. Minggu lalu kita melihat keterbatasan embedding statis: satu kata hanya punya satu vektor. Hari ini kita mempelajari jawabannya, yaitu Transformer dan model bahasa IndoBERT, yang memberi setiap kata vektor sesuai konteksnya. Kita juga akan memakai teknik ini untuk ekstraksi informasi, khususnya mengenali nama orang, tempat, dan organisasi dalam teks.

## P11-S02

Setelah pertemuan ini, Anda diharapkan mampu menjelaskan self-attention, Transformer, dan pre-training BERT; melakukan fine-tuning IndoBERT untuk klasifikasi teks; menerapkan named entity recognition sebagai klasifikasi token; dan membandingkan IndoBERT dengan baseline klasik secara adil. Materi kita bagi tiga: Transformer dan BERT, fine-tuning, serta ekstraksi informasi.

## P11-S03

Perhatikan kalimat dari data uji ini: dia ditunjuk melatih Real Madrid oleh Presiden Florentino Perez. Model CRF yang kita latih menebak Real Madrid sebagai tempat. Padahal yang benar adalah organisasi, yaitu klub sepak bola. Madrid memang nama kota. Yang membuatnya bermakna klub adalah kata melatih di sebelah kirinya. Bagaimana model bisa membaca konteks seperti ini? Itulah yang ditawarkan Transformer.

## P11-S04

Di pertemuan sepuluh, BiGRU membaca kata satu per satu. Informasi dari kata pertama harus diwariskan melalui banyak langkah, dan prosesnya tidak bisa diparalelkan. Transformer, yang diperkenalkan tahun dua ribu tujuh belas, mengubah cara ini: setiap kata langsung melihat semua kata lain melalui self-attention, dan semuanya bisa dihitung paralel di GPU. Hasilnya adalah embedding kontekstual. Kata bisa dalam bisa datang dan bisa ular kini punya vektor berbeda, dan Madrid setelah kata melatih berbeda dari Madrid setelah berlibur ke.

## P11-S05

Bagian pertama adalah Transformer dan BERT. Intinya adalah self-attention: setiap kata menanyai semua kata lain untuk menentukan seberapa penting kata-kata itu baginya.

## P11-S06

Self-attention memakai tiga vektor untuk setiap kata. Query adalah informasi apa yang saya cari. Key adalah informasi apa yang saya tawarkan. Value adalah isi yang saya berikan bila dipilih. Skor dihitung dari perkalian query dengan key, dibagi akar dimensi, lalu diubah menjadi bobot dengan softmax. Keluarannya adalah campuran value semua kata sesuai bobot itu. Pada contoh tiga token di Excel, kata enak memberi perhatian tiga puluh tujuh persen ke makanan, dua puluh dua persen ke tidak, dan empat puluh satu persen ke dirinya sendiri. Jadi vektor keluaran enak sudah bercampur dengan konteksnya.

## P11-S07

Dalam satu blok Transformer, embedding token ditambah embedding posisi, lalu masuk ke multi-head self-attention, normalisasi, dan lapisan feed-forward. Blok ini ditumpuk dua belas kali pada BERT-base. Multi-head berarti beberapa attention berjalan paralel. Satu head bisa fokus pada negasi, head lain pada nama entitas. Karena Transformer tidak membaca berurutan, informasi urutan ditambahkan melalui embedding posisi. BERT-base memiliki dua belas lapisan, dua belas head, dan vektor tujuh ratus enam puluh delapan dimensi.

## P11-S08

Bagaimana BERT belajar bahasa? Dengan menebak kata yang ditutup. Pada kalimat saya mask nasi goreng di warung itu karena mask, model belajar menebak makan atau beli, dan enak atau lapar, dari konteks kiri dan kanan sekaligus. Ini disebut masked language modeling, dan tidak membutuhkan label: cukup teks mentah. IndoBERT dilatih dengan cara ini pada Indo4B, sekitar empat miliar kata berbahasa Indonesia. Setelah itu, model yang sudah memahami bahasa disesuaikan dengan sedikit data berlabel untuk tugas kita. Proses inilah yang disebut fine-tuning.

## P11-S09

BERT memecah kata menjadi subkata dengan WordPiece. Misalnya pelayanannya bisa dipecah menjadi pelayanan dan pagar pagar nya. Tanda pagar ganda menandakan lanjutan kata. Karena kata apa pun bisa dipecah menjadi potongan yang dikenal, tidak ada kata yang benar-benar di luar kosakata. Contoh di slide adalah ilustrasi; pecahan sebenarnya bergantung kosakata model, dan Anda bisa memeriksanya di notebook. Ada juga token khusus CLS di awal kalimat, yang vektornya dipakai untuk klasifikasi.

## P11-S10

Ada beberapa model bahasa untuk bahasa Indonesia. IndoBERT dari IndoNLU tersedia dalam versi lite dengan sebelas koma tujuh juta parameter, base dengan seratus dua puluh empat koma lima juta, dan large dengan tiga ratus tiga puluh lima juta. Ada juga IndoBERT dari IndoLEM, serta XLM-RoBERTa yang multibahasa dan kuat untuk teks campuran bahasa. Untuk praktik, mulailah dari IndoBERT base atau lite di GPU T4 Colab, dan naik ke large hanya jika waktu dan memori mencukupi.

## P11-S11

Bagian kedua adalah fine-tuning: mengambil model umum lalu menyesuaikannya untuk tugas kita dengan menambahkan kepala klasifikasi dan melatihnya beberapa epoch.

## P11-S12

Dengan pustaka Hugging Face, fine-tuning cukup beberapa baris. Muat tokenizer dan model dengan jumlah label tiga, atur learning rate dua kali sepuluh pangkat minus lima, batch enam belas, tiga epoch, lalu jalankan Trainer. Kepala klasifikasi adalah lapisan linear dari vektor CLS ke tiga kelas. Learning rate dibuat kecil agar model menyesuaikan diri tanpa menghapus pengetahuan bahasanya. Yang terpenting, pakai pembagian data yang sama dengan pertemuan lima sampai sepuluh agar perbandingannya adil.

## P11-S13

Seberapa baik IndoBERT? Ini hasil benchmark IndoNLU pada data uji resmi SmSA. fastText mencapai tujuh puluh enam sampai delapan puluh dua, mBERT delapan puluh empat, IndoBERT-base delapan puluh tujuh koma tujuh tiga, dan IndoBERT-large sembilan puluh dua koma tujuh dua. Baseline kita di pertemuan enam dan sepuluh mendapat nol koma tujuh sembilan satu dan nol koma delapan satu satu. Tetapi hati-hati: data ujinya berbeda, jadi angka-angka ini tidak setara. Di Tugas 9, Anda akan melakukan fine-tuning IndoBERT pada split yang sama dengan baseline Anda sendiri, sehingga perbandingannya benar-benar adil.

## P11-S14

Ada beberapa hal yang sering terlupa. Gunakan GPU; di CPU, fine-tuning bisa lebih dari tiga puluh menit. Awasi overfitting: jika loss validasi mulai naik, hentikan dan simpan epoch terbaik. Hasil bisa berbeda sekitar satu poin antar-run, jadi bila sempat laporkan rata-rata beberapa seed. Periksa juga berapa ulasan yang terpotong oleh batas panjang token. Terakhir, tulis model card saat membagikan model, dan pertimbangkan versi lite jika model akan di-deploy.

## P11-S15

Bagian ketiga adalah ekstraksi informasi, yaitu mengubah teks menjadi data terstruktur. Kita mulai dari named entity recognition, yang menemukan nama orang, tempat, dan organisasi.

## P11-S16

NER dikerjakan sebagai klasifikasi token dengan skema BIO. B atau begin menandai token pertama entitas, I atau inside menandai token lanjutannya, dan O menandai token yang bukan entitas. Real mendapat label B-ORG dan Madrid I-ORG; Florentino B-PER dan Perez I-PER. Jadi setiap kata diberi satu label, seperti klasifikasi teks tetapi per kata. IndoBERT melakukannya dengan AutoModelForTokenClassification.

## P11-S17

Kita memakai dataset NERGrit dari IndoNLU, berisi kalimat Wikipedia dengan label orang, tempat, dan organisasi. Ada seribu enam ratus tujuh puluh dua kalimat latih, dua ratus sembilan validasi, dan dua ratus sembilan uji. Perhatikan bahwa delapan puluh tujuh persen token berlabel O, dan organisasi adalah entitas paling sedikit. Ketidakseimbangan ini mirip kelas netral di pertemuan enam.

## P11-S18

Sebagai baseline, kita melatih Conditional Random Field. Fiturnya sederhana: kata dalam huruf kecil, awalan dan akhiran, huruf kapital, serta kata di kiri dan kanan. CRF juga mempelajari transisi label, misalnya B-ORG biasanya diikuti I-ORG. Pelatihannya hanya sekitar empat detik di CPU. Hasilnya, F1 tempat nol koma tujuh empat dua, orang nol koma enam tujuh, dan organisasi hanya nol koma empat empat sembilan, dengan recall nol koma tiga tujuh satu. Nama organisasi sering mirip nama tempat.

## P11-S19

Sekarang bandingkan pada data uji yang sama. CRF kita mendapat F1 enam puluh tujuh koma dua. IndoBERT-base dalam makalah IndoNLU mendapat enam puluh sembilan koma delapan tujuh, hanya sedikit di atas CRF. Namun model yang lebih besar unggul jelas: IndoBERT-large tujuh puluh tujuh koma enam dan XLM-R base tujuh puluh sembilan koma nol sembilan. Pelajarannya, pada data sekecil ini baseline klasik yang dirancang dengan baik tetap kompetitif, sehingga perbandingan dengan baseline selalu wajib dilakukan.

## P11-S20

Mari lihat kesalahannya. Real Madrid ditebak tempat, Luna Sea yang merupakan band ditebak orang, dan Pertamina tidak dikenali sama sekali. Ingat, NER dinilai di tingkat entitas dengan exact match: entitas dianggap benar hanya jika jenis dan batasnya tepat. Jika model menandai Sunshine Corazon padahal labelnya hanya Corazon, itu dihitung satu false positive dan satu false negative. Sebagian besar kesalahan muncul ketika jenis entitas bergantung pada konteks, dan di situlah embedding kontekstual Transformer membantu.

## P11-S21

Setelah entitas ditemukan, kita bisa melangkah lebih jauh ke ekstraksi relasi, misalnya triplet Florentino Perez, presiden dari, Real Madrid. Ada tiga pendekatan: berbasis pola yang tepat tetapi cakupannya kecil, klasifikasi relasi yang butuh data berlabel, dan LLM dengan keluaran JSON yang akan kita bahas di pertemuan tiga belas. Hasilnya bisa dipakai untuk membangun knowledge graph dari berita atau mengisi basis data secara otomatis.

## P11-S22

Untuk praktik, buka notebook pertemuan sebelas dan aktifkan GPU T4. Ada empat langkah: melihat tokenisasi WordPiece, melakukan fine-tuning IndoBERT pada split yang sama, menjalankan NER dengan baseline CRF dan IndoBERT, lalu mengevaluasi dan membagikan model. Jika GPU penuh, pakai IndoBERT lite. File Excel pendamping berisi hitungan self-attention dan F1 NER secara manual.

## P11-S23

Tugas 9 dikerjakan per kelompok dan dikumpulkan sebelum pertemuan dua belas. Lakukan fine-tuning IndoBERT pada dataset tim dengan split yang sama, bandingkan macro-F1-nya dengan TF-IDF dan embedding, lalu terapkan NER untuk mengekstrak orang, tempat, dan organisasi dari minimal dua puluh berita. Terakhir, bagikan model Anda di Hugging Face Hub beserta model card yang menjelaskan data, metrik, batasan, dan cara pakainya.

## P11-S24

Sebagai penutup, ada empat hal yang perlu Anda ingat. Pertama, self-attention membuat setiap kata melihat semua kata lain, sehingga menghasilkan embedding kontekstual. Kedua, BERT belajar bahasa dari teks mentah, lalu di-fine-tune untuk tugas kita. Ketiga, NER adalah klasifikasi token dengan label BIO dan dinilai dengan F1 tingkat entitas. Keempat, baseline klasik tetap wajib: CRF enam puluh tujuh koma dua, dibanding IndoBERT-base enam puluh sembilan koma sembilan. Pertemuan berikutnya kita membahas pencarian semantik, hybrid search, dan BERTopic. Terima kasih, wassalamu’alaikum warahmatullahi wabarakatuh.
