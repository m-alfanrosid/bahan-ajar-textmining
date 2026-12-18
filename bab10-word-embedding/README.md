# Bab 10 — Word Embedding dan Deep Learning untuk Teks

Bahan pendamping **Bab 10** *Buku Ajar Web dan Text Mining dengan Python* (Rosid & Findawati).

[![Buka di Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/m-alfanrosid/bahan-ajar-textmining/blob/main/bab10-word-embedding/Praktikum_Bab10_Word_Embedding.ipynb)

## Isi folder

| Berkas | Keterangan |
|---|---|
| `Praktikum_Bab10_Word_Embedding.ipynb` | Notebook praktikum (Google Colab) |
| `Hitung_Manual_Bab10_Kemiripan_Embedding.xlsx` | Hitungan manual langkah demi langkah untuk contoh di buku |

## Kebutuhan

- GPU: Opsional (BiGRU)
- Internet: Ya (data contoh)

## Catatan

- Hasil BiGRU dapat sedikit berbeda setiap kali dilatih.

## Angka acuan dari buku

Dengan pengaturan bawaan, hasil Anda seharusnya sama atau sangat dekat dengan angka berikut:

- enak–lezat 0,759; murah–mahal 0,705
- Macro-F1 uji: TF-IDF+SVM 0,791; rata-rata Word2Vec+LR 0,811; fastText+BiGRU 0,803

Latihan di akhir bab buku sengaja tidak disertai kunci jawaban. Gunakan notebook dan Excel untuk memeriksa langkah hitung Anda.
