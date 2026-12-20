"""Langkah 9 RAG: antarmuka chat dengan Gradio.

    python app.py                 # lalu buka http://127.0.0.1:7860
Di Hugging Face Spaces, berkas ini dijalankan otomatis. Simpan LLM_API_KEY di Settings → Secrets.
"""
import os
import gradio as gr
from rag import AsistenRAG

FOLDER_INDEKS = os.environ.get("FOLDER_INDEKS", "indeks")
if not os.path.exists(os.path.join(FOLDER_INDEKS, "potongan.json")):   # Spaces: bangun indeks saat pertama jalan
    import subprocess, sys
    subprocess.run([sys.executable, "siapkan_indeks.py", "dokumen", FOLDER_INDEKS], check=True)
asisten = AsistenRAG(FOLDER_INDEKS)

def format_sumber(h):
    if not h["konteks"]:
        return "_Tidak ada potongan yang dipakai._"
    baris = [f"**Status:** {h['status']} · skor BM25 teratas {h['skor_puncak']} · {h['llm']} · {h['detik']} detik\n"]
    for p in h["konteks"]:
        tanda = "✅ dikutip" if p in h["sumber"] else "◻️ konteks"
        hal = f", hlm. {p['halaman']}" if p.get("halaman") else ""
        baris.append(f"{tanda} **[{p['id']}]** _{p['sumber']}{hal}_ — {p['teks'][:300]}…")
    return "\n\n".join(baris)

def tanya(pesan, riwayat, metode, k):
    h = asisten.jawab(pesan, metode=metode, k=int(k))
    riwayat = riwayat + [{"role": "user", "content": pesan}, {"role": "assistant", "content": h["jawaban"]}]
    return "", riwayat, format_sumber(h)

with gr.Blocks(title="Asisten Materi Web dan Text Mining") as demo:
    gr.Markdown("## Asisten Materi Web dan Text Mining\nJawaban hanya diambil dari naskah kuliah dan selalu disertai sitasi. "
                "Bila jawabannya tidak ada di materi, asisten akan mengatakannya.")
    with gr.Row():
        with gr.Column(scale=3):
            chat = gr.Chatbot(height=420, label="Percakapan")
            kotak = gr.Textbox(placeholder="Contoh: Berapa nilai k pada reciprocal rank fusion?", label="Pertanyaan")
            gr.Examples(["Berapa nilai k pada reciprocal rank fusion?", "Apa itu metode elbow?",
                         "Berapa harga langganan bulanan ChatGPT Plus?"], inputs=kotak)
        with gr.Column(scale=2):
            metode = gr.Radio(["bm25", "dense", "hybrid"], value="bm25", label="Retriever",
                              info="dense dan hybrid aktif bila indeks dibangun dengan --dense")
            k = gr.Slider(1, 8, value=3, step=1, label="Jumlah potongan konteks (top-k)")
            sumber = gr.Markdown(label="Sumber")
    kotak.submit(tanya, [kotak, chat, metode, k], [kotak, chat, sumber])

if __name__ == "__main__":
    demo.launch()
