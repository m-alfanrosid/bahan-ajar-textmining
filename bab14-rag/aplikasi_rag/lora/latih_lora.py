"""Melatih adapter QLoRA untuk generator RAG (Subbab 14.14). Jalankan di Colab dengan GPU T4.

    pip install -q transformers peft bitsandbytes accelerate datasets
    python lora/latih_lora.py lora/data_latih.jsonl lora/adapter_rag

Hasilnya folder adapter (beberapa MB) yang dipasang di atas model dasar oleh rag.py
bila LLM_LORA=lora/adapter_rag dan SUMBER_LLM=hf.
"""
import json, sys, torch
from datasets import Dataset
from transformers import (AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig,
                          Trainer, TrainingArguments, DataCollatorForSeq2Seq)
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training

MODEL = "Qwen/Qwen2.5-1.5B-Instruct"
data_latih, folder_adapter = sys.argv[1], sys.argv[2]

# 1. Model dasar dimuat 4-bit (QLoRA): bobotnya beku dan hemat memori
tok = AutoTokenizer.from_pretrained(MODEL)
bnb = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                         bnb_4bit_compute_dtype=torch.float16,
                         bnb_4bit_use_double_quant=True)
model = AutoModelForCausalLM.from_pretrained(MODEL, quantization_config=bnb,
                                             device_map="auto")
model = prepare_model_for_kbit_training(model)

# 2. Adapter LoRA pada empat proyeksi attention
cfg = LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05, bias="none",
                 target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
                 task_type="CAUSAL_LM")
model = get_peft_model(model, cfg)
model.print_trainable_parameters()

# 3. Tokenisasi: loss hanya dihitung pada jawaban, bukan pada prompt
def siapkan(c):
    pesan = c["messages"]
    prompt = tok.apply_chat_template(pesan[:1], tokenize=False,
                                     add_generation_prompt=True)
    lengkap = prompt + pesan[1]["content"] + tok.eos_token
    ids_p = tok(prompt, add_special_tokens=False)["input_ids"]
    ids = tok(lengkap, add_special_tokens=False, truncation=True,
              max_length=1024)["input_ids"]
    label = [-100] * len(ids_p) + ids[len(ids_p):]
    return {"input_ids": ids, "attention_mask": [1] * len(ids),
            "labels": label[:len(ids)]}

baris = [json.loads(b) for b in open(data_latih, encoding="utf-8")]
ds = Dataset.from_list(baris).map(siapkan, remove_columns=["messages"])
ds = ds.train_test_split(test_size=0.1, seed=42)

# 4. Pelatihan
args = TrainingArguments(
    output_dir="lora/checkpoint", num_train_epochs=3,
    per_device_train_batch_size=4, gradient_accumulation_steps=4,
    learning_rate=2e-4, lr_scheduler_type="cosine", warmup_steps=2,
    logging_steps=5, eval_strategy="epoch", save_strategy="no",
    fp16=True, report_to="none", seed=42)
trainer = Trainer(model=model, args=args, train_dataset=ds["train"],
                  eval_dataset=ds["test"],
                  data_collator=DataCollatorForSeq2Seq(tok, padding=True))
trainer.train()

# 5. Simpan HANYA adapter
model.save_pretrained(folder_adapter); tok.save_pretrained(folder_adapter)
print("adapter disimpan di", folder_adapter)
