# Bab 2 — Web Mining dan Pengumpulan Data Teks

Bahan pendamping **Bab 2** *Buku Ajar Web dan Text Mining dengan Python* (Rosid & Findawati).

[![Buka di Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/m-alfanrosid/bahan-ajar-textmining/blob/main/bab02-web-mining/Praktikum_Bab02_Web_Mining.ipynb)

## Isi folder

| Berkas | Keterangan |
|---|---|
| `Praktikum_Bab02_Web_Mining.ipynb` | Notebook praktikum (Google Colab) |
| `Hitung_Manual_Bab02_PageRank_HITS.xlsx` | Hitungan manual langkah demi langkah untuk contoh di buku |

## Kebutuhan

- GPU: Tidak
- Internet: Ya (bagian A–D)

## Catatan

- Bagian A–D mengambil data dari internet (quotes.toscrape.com, Google Play); jalankan di Google Colab.
- Bagian F (PageRank dan HITS) berjalan tanpa internet dan hasilnya sama dengan Excel.
- Keluaran `dataset_anonim.csv` dipakai oleh notebook Bab 3–7 bila diunggah ke sesi Colab yang sama.

## Angka acuan dari buku

Dengan pengaturan bawaan, hasil Anda seharusnya sama atau sangat dekat dengan angka berikut:

- PageRank iterasi 1: Beranda 0,285; Aduan 0,257; Kontak 0,285
- PageRank konvergen: Beranda 0,299; Kontak 0,259; Aduan 0,212
- HITS: authority Aduan 0,788; hub Beranda 0,657

Latihan di akhir bab buku sengaja tidak disertai kunci jawaban. Gunakan notebook dan Excel untuk memeriksa langkah hitung Anda.
