# Bab 14 — Retrieval-Augmented Generation (RAG)

Bahan pendamping **Bab 14** *Buku Ajar Web dan Text Mining dengan Python* (Rosid & Findawati).

[![Buka di Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/m-alfanrosid/bahan-ajar-textmining/blob/main/bab14-rag/Praktikum_Bab14_RAG.ipynb)

## Isi folder

| Berkas | Keterangan |
|---|---|
| `Praktikum_Bab14_RAG.ipynb` | Notebook praktikum (Google Colab) |
| `Hitung_Manual_Bab14_Evaluasi_RAG.xlsx` | Hitungan manual langkah demi langkah untuk contoh di buku |
| `chunks.json` | Data pendamping: 162 potongan naskah kuliah |
| `aplikasi_rag/` | Aplikasi RAG lengkap (Langkah 1–10 di buku): indeks, retriever, LLM, sitasi, evaluasi, antarmuka Gradio, dan subfolder `lora/` untuk pengembangan RAG + LoRA (Subbab 14.14). Lihat README di dalamnya. |

## Kebutuhan

- GPU: Ya untuk `SUMBER = "hf"` dan untuk bagian I (pelatihan adapter LoRA)
- Internet: Ya

## Catatan

- `chunks.json` berisi 162 potongan naskah materi kuliah yang dipakai sebagai basis pengetahuan. ID `P6`–`P13` adalah nomor pertemuan kuliah asal naskah (dasar Bab 7, 8, dan 9–13).
- Sakelar `SUMBER` dan `PAKAI_MINILM` sama dengan Bab 12–13.

## Angka acuan dari buku

Dengan pengaturan bawaan, hasil Anda seharusnya sama atau sangat dekat dengan angka berikut:

- Retrieval 16 pertanyaan (MRR@10): BM25 0,865; dense 0,277; hybrid 0,622
- Jawaban benar 16/16 (manual); 4/4 pertanyaan di luar materi ditolak
- Data latih LoRA: 12 pasangan contoh → 48 contoh (38 menjawab, 10 menolak); adapter r = 16 melatih 4.358.144 parameter
- Tabel 14.17 di buku (dengan/tanpa adapter) adalah contoh ilustratif; jalankan bagian I untuk angka Anda sendiri

Latihan di akhir bab buku sengaja tidak disertai kunci jawaban. Gunakan notebook dan Excel untuk memeriksa langkah hitung Anda.
