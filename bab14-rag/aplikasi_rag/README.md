---
title: Asisten Materi Web dan Text Mining
emoji: 📚
colorFrom: green
colorTo: blue
sdk: gradio
app_file: app.py
pinned: false
---

# Aplikasi RAG: Asisten Materi Web dan Text Mining

Aplikasi RAG lengkap pendamping **Bab 14** *Buku Ajar Web dan Text Mining dengan Python*. Asisten menjawab pertanyaan hanya dari dokumen di folder `dokumen/`, selalu menyebut sumbernya, dan menolak bila jawabannya tidak ada.

| Berkas | Langkah di buku | Isi |
|---|---|---|
| `siapkan_indeks.py` | 1–3 | Membaca dokumen (.md, .txt, .pdf, .docx, .html), membersihkan, memotong, membangun indeks |
| `rag.py` | 4–7 | Retriever (BM25, dense, hybrid), prompt, LLM, sitasi, penolakan, log |
| `evaluasi.py` | 8 | Hit@1, Hit@3, MRR@10, ketepatan jawaban, penolakan |
| `app.py` | 9 | Antarmuka chat Gradio |
| `dokumen/` | — | Contoh basis pengetahuan: naskah kuliah (162 potongan) |
| `soal_uji.jsonl` | 8 | 20 pertanyaan uji beserta potongan emas |
| `rekaman.json` | 5 | Jawaban LLM terekam untuk 20 pertanyaan uji (mode tanpa API) |
| `lora/` | 14.14 | Pengembangan: data latih RAFT dan pelatihan adapter QLoRA untuk generator (lihat `lora/README.md`) |

## Menjalankan di komputer atau Colab

```bash
pip install -r requirements.txt
python siapkan_indeks.py dokumen/ indeks/          # tambahkan --dense untuk MiniLM
python evaluasi.py indeks/ soal_uji.jsonl bm25     # MRR@10 0,865; 15/16 benar otomatis; 4/4 ditolak
python app.py                                      # buka http://127.0.0.1:7860
```

Tanpa kunci API, aplikasi memakai jawaban terekam (`SUMBER_LLM=rekaman`) sehingga hanya 20 pertanyaan uji yang dapat dijawab. Untuk LLM sungguhan:

```bash
export SUMBER_LLM=api
export LLM_API_KEY=...                              # jangan pernah ditulis di kode
export LLM_BASE_URL=https://api.groq.com/openai/v1  # layanan apa pun yang kompatibel dengan API OpenAI
export LLM_MODEL=llama-3.1-8b-instant
```

Untuk model terbuka di GPU sendiri: `SUMBER_LLM=hf`, `LLM_HF=Qwen/Qwen2.5-1.5B-Instruct`, dan bila ada adapter LoRA, `LLM_LORA=lora/adapter_rag`.

Di Colab, jalankan `import app; app.demo.launch(share=True)` untuk mendapat tautan publik sementara.

## Mengganti dokumen

Hapus isi `dokumen/`, masukkan dokumen Anda, jalankan ulang `siapkan_indeks.py`, lalu buat `soal_uji.jsonl` baru. Dokumen dengan judul bagian (`## ` di Markdown atau Heading di Word) dipotong per bagian; dokumen lain dipotong dengan jendela 120 kata dan tumpang-tindih sekitar 30 kata tanpa memotong kalimat.

## Hosting di Hugging Face Spaces

1. Buat Space baru dengan SDK **Gradio**.
2. Unggah seluruh isi folder ini (README.md ini sudah berisi konfigurasi Space di bagian atas).
3. Di **Settings → Variables and secrets**, tambahkan secret `LLM_API_KEY` serta variabel `SUMBER_LLM=api`, `LLM_BASE_URL`, dan `LLM_MODEL`.
4. Space membangun indeks otomatis saat pertama dijalankan.

Space bersifat publik secara bawaan: jangan unggah dokumen yang tidak boleh dibaca umum.
