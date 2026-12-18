# Bab 12 — Pencarian Semantik, Hybrid Search, dan BERTopic

Bahan pendamping **Bab 12** *Buku Ajar Web dan Text Mining dengan Python* (Rosid & Findawati).

[![Buka di Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/m-alfanrosid/bahan-ajar-textmining/blob/main/bab12-semantic-search/Praktikum_Bab12_Semantic_Hybrid_BERTopic.ipynb)

## Isi folder

| Berkas | Keterangan |
|---|---|
| `Praktikum_Bab12_Semantic_Hybrid_BERTopic.ipynb` | Notebook praktikum (Google Colab) |
| `Hitung_Manual_Bab12_RRF_Hybrid.xlsx` | Hitungan manual langkah demi langkah untuk contoh di buku |

## Kebutuhan

- GPU: Opsional
- Internet: Ya

## Catatan

- `PAKAI_MINILM = True` memakai embedding kalimat MiniLM; `False` memakai cadangan fastText (angka di buku memakai cadangan).

## Angka acuan dari buku

Dengan pengaturan bawaan, hasil Anda seharusnya sama atau sangat dekat dengan angka berikut:

- MAP (30 aduan, 5 kueri): BM25 0,714; dense 0,688; hybrid RRF 0,745
- BERTopic (UMAP + K-Means 10): coherence 0,621

Latihan di akhir bab buku sengaja tidak disertai kunci jawaban. Gunakan notebook dan Excel untuk memeriksa langkah hitung Anda.
