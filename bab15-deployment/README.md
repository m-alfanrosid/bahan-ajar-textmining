# Bab 15 — Deployment, Model Card, dan Pemantauan

Bahan pendamping **Bab 15** *Buku Ajar Web dan Text Mining dengan Python* (Rosid & Findawati).

[![Buka di Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/m-alfanrosid/bahan-ajar-textmining/blob/main/bab15-deployment/Praktikum_Bab15_Deployment.ipynb)

## Isi folder

| Berkas | Keterangan |
|---|---|
| `Praktikum_Bab15_Deployment.ipynb` | Notebook praktikum (Google Colab) |
| `Hitung_Manual_Bab15_Penilaian_Proyek.xlsx` | Hitungan manual langkah demi langkah untuk contoh di buku |

## Kebutuhan

- GPU: Tidak
- Internet: Ya

## Catatan

- Gradio `share=True` memberi tautan publik sementara untuk demo.
- Kunci versi scikit-learn di `requirements.txt` saat meng-hosting di Hugging Face Spaces.
- Excel berisi rubrik penilaian presentasi proyek dan penilaian sejawat; skor di dalamnya hanya contoh.

## Angka acuan dari buku

Dengan pengaturan bawaan, hasil Anda seharusnya sama atau sangat dekat dengan angka berikut:

- Model 434 KB, 9.330 fitur; API median ±2,9 ms (bergantung mesin)
- Kata asing: uji SmSA 7,2%; 30 aduan 18,5%; naskah kuliah 34,1%

Latihan di akhir bab buku sengaja tidak disertai kunci jawaban. Gunakan notebook dan Excel untuk memeriksa langkah hitung Anda.
