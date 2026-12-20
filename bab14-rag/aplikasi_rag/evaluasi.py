"""Langkah 8 RAG: evaluasi retrieval (Hit@k, MRR) dan jawaban (kunci, penolakan, sitasi).

    python evaluasi.py indeks/ soal_uji.jsonl [bm25|dense|hybrid]

soal_uji.jsonl berisi satu pertanyaan per baris:
    {"id": "T01", "pertanyaan": "...", "emas": ["P12-S10"], "kunci": ["60"]}
"emas" kosong berarti jawabannya memang tidak ada di dokumen (sistem harus menolak).
"""
import json, sys
import pandas as pd
from rag import AsistenRAG, TIDAK

def evaluasi(folder_indeks, berkas_soal, metode="bm25"):
    a = AsistenRAG(folder_indeks, log=None)
    soal = [json.loads(b) for b in open(berkas_soal, encoding="utf-8") if b.strip()]
    ret, jaw = [], []
    for s in soal:
        if s["emas"]:
            top10, _ = a.cari(s["pertanyaan"], metode, k=10)
            pos = [r for r, p in enumerate(top10, 1) if p["id"] in s["emas"]]
            ret.append({"id": s["id"], "Hit@1": float(bool(pos) and pos[0] == 1), "Hit@3": float(bool(pos) and pos[0] <= 3),
                        "MRR@10": 1 / pos[0] if pos else 0.0})
        h = a.jawab(s["pertanyaan"], metode)
        tolak = TIDAK.lower().rstrip(".") in h["jawaban"].lower()
        benar = (any(k.lower() in h["jawaban"].lower() for k in s["kunci"]) and not tolak) if s["emas"] else tolak
        jaw.append({"id": s["id"], "dapat dijawab": bool(s["emas"]), "benar (otomatis)": benar, "status": h["status"],
                    "jawaban": h["jawaban"]})
    R, J = pd.DataFrame(ret), pd.DataFrame(jaw)
    print(f"LLM: {a.nama_llm} | retriever: {metode} | {len(soal)} pertanyaan\n")
    print("Retrieval (pertanyaan yang dapat dijawab):"); print(R[["Hit@1", "Hit@3", "MRR@10"]].mean().round(3).to_string(), "\n")
    dj = J[J["dapat dijawab"]]; tj = J[~J["dapat dijawab"]]
    print(f"Jawaban benar (pencocokan kata kunci): {int(dj['benar (otomatis)'].sum())}/{len(dj)}")
    print(f"Pertanyaan di luar dokumen ditolak   : {int(tj['benar (otomatis)'].sum())}/{len(tj)}")
    print("Status:", J["status"].value_counts().to_dict())
    J.to_csv("hasil_evaluasi.csv", index=False)
    print("\nRincian per pertanyaan → hasil_evaluasi.csv (periksa jawaban yang 'salah' secara manual).")
    return R, J

if __name__ == "__main__":
    evaluasi(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "bm25")
