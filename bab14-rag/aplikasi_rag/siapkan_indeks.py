"""Langkah 1–3 RAG: membaca dokumen, memotongnya (chunking), dan membangun indeks.

Pemakaian:
    python siapkan_indeks.py dokumen/ indeks/            # BM25 saja
    python siapkan_indeks.py dokumen/ indeks/ --dense    # BM25 + embedding MiniLM

Hasil di folder indeks/: potongan.json (teks + metadata) dan, bila --dense,
vektor.npy (embedding ternormalisasi).
"""
import argparse, json, os, re, sys, time
from pathlib import Path

# ---------------------------------------------------------------- Langkah 1
def baca_dokumen(folder):
    """Kembalikan daftar {"sumber", "halaman", "teks"} dari .md, .txt, .pdf, .docx, .html."""
    hasil = []
    for p in sorted(Path(folder).rglob("*")):
        ext = p.suffix.lower()
        try:
            if ext in (".md", ".txt"):
                hasil.append({"sumber": p.name, "halaman": None, "teks": p.read_text(encoding="utf-8")})
            elif ext == ".pdf":
                from pypdf import PdfReader
                for i, hal in enumerate(PdfReader(str(p)).pages, 1):
                    hasil.append({"sumber": p.name, "halaman": i, "teks": hal.extract_text() or ""})
            elif ext == ".docx":
                import docx
                d = docx.Document(str(p))
                # judul (Heading) diberi tanda "## " agar pemotongan berbasis struktur bisa dipakai
                baris = [("## " + q.text) if q.style.name.startswith("Heading") else q.text for q in d.paragraphs]
                hasil.append({"sumber": p.name, "halaman": None, "teks": "\n\n".join(baris)})
            elif ext in (".html", ".htm"):
                from bs4 import BeautifulSoup
                sup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
                for t in sup(["script", "style", "nav", "footer"]): t.decompose()
                hasil.append({"sumber": p.name, "halaman": None, "teks": sup.get_text("\n")})
        except Exception as e:
            print(f"  ! {p.name} dilewati: {type(e).__name__}: {e}", file=sys.stderr)
    return hasil

def bersihkan(teks):
    teks = teks.replace("\u00ad", "")                       # soft hyphen dari PDF
    teks = re.sub(r"(\w)-\n(\w)", r"\1\2", teks)            # kata terpotong di akhir baris PDF
    teks = re.sub(r"[ \t]+", " ", teks)
    teks = re.sub(r"\n{3,}", "\n\n", teks)
    return teks.strip()

# ---------------------------------------------------------------- Langkah 2
def pecah_kalimat(teks):
    teks = re.sub(r"\s+", " ", teks)
    return [k.strip() for k in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"“(])", teks) if k.strip()]

def potong_jendela(teks, maks_kata=120, tumpang_kata=30):
    """Jendela geser berbasis kalimat: kalimat tidak pernah dipotong di tengah."""
    kal, hasil, kini = pecah_kalimat(teks), [], []
    for k in kal:
        if kini and sum(len(x.split()) for x in kini) + len(k.split()) > maks_kata:
            hasil.append(" ".join(kini))
            ekor, n = [], 0                                     # bawa beberapa kalimat terakhir sebagai tumpang-tindih
            for x in reversed(kini):
                if n + len(x.split()) > tumpang_kata: break
                ekor.insert(0, x); n += len(x.split())
            kini = ekor
        kini.append(k)
    if kini: hasil.append(" ".join(kini))
    return hasil

def potong_dokumen(dok, maks_kata=120, tumpang_kata=30):
    """Pemotongan berbasis struktur bila ada judul '## ', selain itu jendela geser."""
    potongan = []
    for d in dok:
        teks, stem = bersihkan(d["teks"]), Path(d["sumber"]).stem
        bagian = re.split(r"^## +(.+)$", teks, flags=re.M)
        if len(bagian) > 1:                                    # [pembuka, judul1, isi1, judul2, isi2, ...]
            for judul, isi in zip(bagian[1::2], bagian[2::2]):
                isi = re.sub(r"\s+", " ", isi).strip()
                if not isi: continue
                sub = [isi] if len(isi.split()) <= 2 * maks_kata else potong_jendela(isi, maks_kata, tumpang_kata)
                for j, s in enumerate(sub, 1):
                    pid = judul.strip() if re.fullmatch(r"[A-Za-z0-9_.-]+", judul.strip()) else f"{stem}-{len(potongan)+1:03d}"
                    potongan.append({"id": pid if len(sub) == 1 else f"{pid}-{j}", "teks": isi if len(sub) == 1 else s,
                                     "sumber": d["sumber"], "halaman": d["halaman"], "judul": judul.strip()})
        else:
            for j, s in enumerate(potong_jendela(teks, maks_kata, tumpang_kata), 1):
                hal = f"H{d['halaman']}-" if d["halaman"] else ""
                potongan.append({"id": f"{stem[:20]}-{hal}{j:02d}", "teks": s, "sumber": d["sumber"],
                                 "halaman": d["halaman"], "judul": ""})
    ids = [p["id"] for p in potongan]
    assert len(ids) == len(set(ids)), "ID potongan harus unik"
    return potongan

# ---------------------------------------------------------------- Langkah 3
NAMA_EMBEDDING = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

def buat_embedding(teks, nama=NAMA_EMBEDDING):
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer(nama)
    return model.encode(teks, normalize_embeddings=True, batch_size=32, show_progress_bar=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder_dokumen"); ap.add_argument("folder_indeks")
    ap.add_argument("--maks-kata", type=int, default=120); ap.add_argument("--tumpang-kata", type=int, default=30)
    ap.add_argument("--dense", action="store_true", help="hitung juga embedding MiniLM (butuh akses Hugging Face)")
    a = ap.parse_args()
    t0 = time.time()
    dok = baca_dokumen(a.folder_dokumen)
    pot = potong_dokumen(dok, a.maks_kata, a.tumpang_kata)
    os.makedirs(a.folder_indeks, exist_ok=True)
    json.dump(pot, open(os.path.join(a.folder_indeks, "potongan.json"), "w"), ensure_ascii=False, indent=1)
    n_kata = [len(p["teks"].split()) for p in pot]
    print(f"{len(dok)} dokumen/halaman → {len(pot)} potongan; rata-rata {sum(n_kata)/len(n_kata):.1f} kata "
          f"(min {min(n_kata)}, maks {max(n_kata)})")
    if a.dense:
        import numpy as np
        np.save(os.path.join(a.folder_indeks, "vektor.npy"), buat_embedding([p["teks"] for p in pot]))
        json.dump({"model": NAMA_EMBEDDING}, open(os.path.join(a.folder_indeks, "info.json"), "w"))
        print("Embedding disimpan.")
    print(f"Selesai dalam {time.time()-t0:.1f} detik → {a.folder_indeks}/")

if __name__ == "__main__":
    main()
