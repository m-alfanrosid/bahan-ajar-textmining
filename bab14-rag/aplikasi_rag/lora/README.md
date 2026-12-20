# Pengembangan: RAG + LoRA (Subbab 14.14)

Folder ini melatih adapter **QLoRA** agar generator model terbuka kecil (bawaan: Qwen2.5-1.5B-Instruct) lebih patuh pada prompt RAG: menyebut sitasi, mengabaikan potongan pengecoh, dan menolak bila jawaban tidak ada di konteks. Pengetahuan tetap berasal dari indeks; adapter hanya membentuk perilaku.

| Berkas | Isi |
|---|---|
| `contoh_qa.jsonl` | 12 pasangan tanya-jawab contoh dari potongan yang **tidak** dipakai soal uji |
| `buat_data_latih.py` | Menyusun data latih bergaya RAFT: potongan emas + pengecoh BM25; 25% contoh tanpa emas → menolak |
| `data_latih.jsonl` | Hasil skrip di atas: 48 contoh (38 menjawab, 10 menolak) |
| `latih_lora.py` | Pelatihan QLoRA (r = 16, α = 32, q/k/v/o_proj) dengan PEFT; **butuh GPU** |

## Langkah

```bash
python siapkan_indeks.py dokumen/ indeks/
python lora/buat_data_latih.py indeks/ lora/contoh_qa.jsonl lora/data_latih.jsonl

# di Colab dengan GPU T4
pip install -q transformers peft bitsandbytes accelerate datasets
python lora/latih_lora.py lora/data_latih.jsonl lora/adapter_rag

# bandingkan tanpa dan dengan adapter pada soal uji yang sama
export SUMBER_LLM=hf LLM_HF=Qwen/Qwen2.5-1.5B-Instruct
python evaluasi.py indeks/ soal_uji.jsonl bm25
export LLM_LORA=lora/adapter_rag
python evaluasi.py indeks/ soal_uji.jsonl bm25
```

12 pasangan contoh hanya untuk mencoba alurnya. Untuk adapter yang berguna, siapkan 300–1.000 pasangan (misalnya dibuat LLM per potongan lalu diperiksa manual). Jangan pernah memakai pertanyaan dari `soal_uji.jsonl` sebagai data latih; skrip akan menolak bila potongan emasnya tumpang-tindih.
