# Bab 4 — Praproses Teks Bahasa Indonesia

Bahan pendamping **Bab 4** *Buku Ajar Web dan Text Mining dengan Python* (Rosid & Findawati).

[![Buka di Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/m-alfanrosid/bahan-ajar-textmining/blob/main/bab04-praproses/Praktikum_Bab04_Praproses.ipynb)

## Isi folder

| Berkas | Keterangan |
|---|---|
| `Praktikum_Bab04_Praproses.ipynb` | Notebook praktikum (Google Colab) |

## Kebutuhan

- GPU: Tidak
- Internet: Ya (data dan kamus)

## Catatan

- Stemming Sastrawi pada 2.096 ulasan memerlukan beberapa menit; hasilnya di-cache per kata unik.
- Kamus normalisasi: Colloquial Indonesian Lexicon (Salsabila dkk., 2018), diunduh langsung dari GitHub.

## Angka acuan dari buku

Dengan pengaturan bawaan, hasil Anda seharusnya sama atau sangat dekat dengan angka berikut:

- Ablasi (macro-F1 validasi): tanpa praproses 0,776; + cleaning 0,770; + normalisasi 0,764; + stopword semua 0,756; negasi dipertahankan 0,765; + stemming 0,776

Latihan di akhir bab buku sengaja tidak disertai kunci jawaban. Gunakan notebook dan Excel untuk memeriksa langkah hitung Anda.
