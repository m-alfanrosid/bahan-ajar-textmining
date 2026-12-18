# Bab 8 — Temu Kembali Informasi: Inverted Index dan BM25

Bahan pendamping **Bab 8** *Buku Ajar Web dan Text Mining dengan Python* (Rosid & Findawati).

[![Buka di Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/m-alfanrosid/bahan-ajar-textmining/blob/main/bab08-temu-kembali-informasi/Praktikum_Bab08_Mesin_Pencari_BM25.ipynb)

## Isi folder

| Berkas | Keterangan |
|---|---|
| `Praktikum_Bab08_Mesin_Pencari_BM25.ipynb` | Notebook praktikum (Google Colab) |
| `Hitung_Manual_Bab08_BM25.xlsx` | Hitungan manual langkah demi langkah untuk contoh di buku |

## Kebutuhan

- GPU: Tidak
- Internet: Tidak (kecuali pip)

## Catatan

- Koleksi 30 aduan warga, 5 kueri, dan penilaian relevansinya ada di dalam notebook.

## Angka acuan dari buku

Dengan pengaturan bawaan, hasil Anda seharusnya sama atau sangat dekat dengan angka berikut:

- Kueri "jalan rusak": BM25 A04 3,551; A01 2,975; AP 0,611
- MAP: TF-IDF 0,695; BM25 0,714; BM25 + sinonim 0,973

Latihan di akhir bab buku sengaja tidak disertai kunci jawaban. Gunakan notebook dan Excel untuk memeriksa langkah hitung Anda.
