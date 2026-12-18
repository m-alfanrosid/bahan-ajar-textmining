# Bab 13 — Model Bahasa Besar, Prompting, dan Peringkasan Teks

Bahan pendamping **Bab 13** *Buku Ajar Web dan Text Mining dengan Python* (Rosid & Findawati).

[![Buka di Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/m-alfanrosid/bahan-ajar-textmining/blob/main/bab13-llm-ringkasan/Praktikum_Bab13_LLM_Prompting_Ringkasan.ipynb)

## Isi folder

| Berkas | Keterangan |
|---|---|
| `Praktikum_Bab13_LLM_Prompting_Ringkasan.ipynb` | Notebook praktikum (Google Colab) |
| `Hitung_Manual_Bab13_TextRank_ROUGE.xlsx` | Hitungan manual langkah demi langkah untuk contoh di buku |

## Kebutuhan

- GPU: Ya untuk `SUMBER = "hf"`
- Internet: Ya

## Catatan

- `SUMBER`: `"hf"` (model terbuka, GPU), `"api"` (kunci di Colab Secrets `LLM_API_KEY`), atau `"rekaman"` (jawaban Claude yang direkam penulis; dipakai otomatis bila dua lainnya gagal).
- Jangan mengirim data pribadi ke API.

## Angka acuan dari buku

Dengan pengaturan bawaan, hasil Anda seharusnya sama atau sangat dekat dengan angka berikut:

- 60 teks uji: LLM zero-shot F1 makro 0,895 (rekaman); SVM 0,797
- ROUGE-1 rata-rata: Lead-2 0,415; TextRank 0,390; LLM 0,625

Latihan di akhir bab buku sengaja tidak disertai kunci jawaban. Gunakan notebook dan Excel untuk memeriksa langkah hitung Anda.
