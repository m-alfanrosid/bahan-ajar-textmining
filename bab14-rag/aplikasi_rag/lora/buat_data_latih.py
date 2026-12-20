"""Menyiapkan data latih LoRA bergaya RAFT untuk generator RAG (Subbab 14.14).

Setiap contoh berisi prompt RAG yang SAMA dengan aplikasi (rag.buat_prompt) dan jawaban
yang diharapkan. Konteksnya meniru kondisi nyata: potongan emas dicampur potongan
pengecoh hasil BM25. Pada sebagian contoh, potongan emas sengaja dibuang sehingga
jawaban yang benar adalah kalimat penolakan. Model belajar dua perilaku sekaligus:
menyebut sitasi dan berani menolak.

    python lora/buat_data_latih.py indeks/ lora/contoh_qa.jsonl lora/data_latih.jsonl

Pertanyaan di soal_uji.jsonl TIDAK boleh dipakai di sini (kebocoran data uji).
"""
import json, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rag import BM25, urut, buat_prompt, TIDAK

def main(folder_indeks, berkas_qa, keluaran, n_pengecoh=2, p_tanpa_emas=0.25, ulang=4, seed=42):
    rng = random.Random(seed)
    pot = json.load(open(Path(folder_indeks) / "potongan.json", encoding="utf-8"))
    per_id = {p["id"]: p for p in pot}
    bm25 = BM25([p["teks"] for p in pot])
    qa = [json.loads(b) for b in open(berkas_qa, encoding="utf-8") if b.strip()]

    # pemeriksaan kebocoran: potongan emas soal uji tidak boleh menjadi potongan emas data latih
    uji = Path(__file__).resolve().parent.parent / "soal_uji.jsonl"
    emas_uji = {e for b in open(uji, encoding="utf-8") for e in json.loads(b).get("emas", [])}
    bocor = [d["pertanyaan"] for d in qa if d["emas"] in emas_uji]
    assert not bocor, f"potongan emas tumpang-tindih dengan soal uji: {bocor}"

    contoh, n_tolak = [], 0
    for d in qa:
        urutan = [pot[i] for i in urut(bm25.skor(d["pertanyaan"])) if pot[i]["id"] != d["emas"]]
        for _ in range(ulang):                          # beberapa variasi konteks per pertanyaan
            pengecoh = rng.sample(urutan[:8], n_pengecoh)
            if rng.random() < p_tanpa_emas:
                konteks, jawaban = pengecoh + [rng.choice(urutan[8:30])], TIDAK
                n_tolak += 1
            else:
                konteks, jawaban = pengecoh + [per_id[d["emas"]]], d["jawaban"]
            rng.shuffle(konteks)
            contoh.append({"messages": [
                {"role": "user", "content": buat_prompt(d["pertanyaan"], konteks)},
                {"role": "assistant", "content": jawaban}]})
    rng.shuffle(contoh)
    with open(keluaran, "w", encoding="utf-8") as f:
        for c in contoh: f.write(json.dumps(c, ensure_ascii=False) + "\n")
    print(f"{len(qa)} pasangan tanya-jawab -> {len(contoh)} contoh latih "
          f"({len(contoh) - n_tolak} menjawab, {n_tolak} menolak) -> {keluaran}")

if __name__ == "__main__":
    main(*sys.argv[1:4])
