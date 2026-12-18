# Bab 11 — Transformer, IndoBERT, dan Pengenalan Entitas Bernama

Bahan pendamping **Bab 11** *Buku Ajar Web dan Text Mining dengan Python* (Rosid & Findawati).

[![Buka di Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/m-alfanrosid/bahan-ajar-textmining/blob/main/bab11-transformer-ner/Praktikum_Bab11_IndoBERT_NER.ipynb)

## Isi folder

| Berkas | Keterangan |
|---|---|
| `Praktikum_Bab11_IndoBERT_NER.ipynb` | Notebook praktikum (Google Colab) |
| `Hitung_Manual_Bab11_Self_Attention_F1_NER.xlsx` | Hitungan manual langkah demi langkah untuk contoh di buku |

## Kebutuhan

- GPU: Ya (GPU T4)
- Internet: Ya (model dan data)

## Catatan

- Aktifkan GPU: *Runtime → Change runtime type → T4 GPU*.
- Bila memori GPU kurang, ganti `NAMA_MODEL` dengan `indobenchmark/indobert-lite-base-p1`.

## Angka acuan dari buku

Dengan pengaturan bawaan, hasil Anda seharusnya sama atau sangat dekat dengan angka berikut:

- Self-attention contoh: bobot 'enak' → (0,373; 0,219; 0,408)
- CRF NERGrit: micro-F1 0,672 (tempat 0,742; orang 0,670; organisasi 0,449)

Latihan di akhir bab buku sengaja tidak disertai kunci jawaban. Gunakan notebook dan Excel untuk memeriksa langkah hitung Anda.
