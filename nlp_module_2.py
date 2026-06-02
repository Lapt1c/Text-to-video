import torch
import json
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"

print("⏳ Incarc modelul NLP local pe CPU (poate dura un pic prima data)...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype="auto",
    device_map="cpu"
)
print("Modelul NLP a fost incarcat cu succes local!")


def proceseaza_text(raw_input):
    system_instruction = """Esti un program automat care genereaza EXCLUSIV cod JSON valid. 
Nu adauga introducere, nu adauga concluzii, nu folosi markdown (fara ```json).
Generati EXACT 3 scene in vectorul "scenes" pentru subiectul cerut.

Structura exacta a raspunsului tau trebuie sa fie:
{
  "plan_general_scenariu": "Rezumatul scurt al clipului.",
  "titlu": "Titlu Video",
  "scenes": [
    {
      "scene_number": 1,
      "script": "Textul narativ in limba romana, maxim 2 propozitii.",
      "on_screen_text": "Text scurt pentru ecran.",
      "keyword": "satelit",
      "audio_path": "",
      "duration": 0.0
    }
  ]
}"""

    mesaje = [
        {"role": "system", "content": system_instruction},
        {"role": "user", "content": f"Genereaza scriptul JSON pentru: {raw_input}"}
    ]

    prompt_formatat = tokenizer.apply_chat_template(
        mesaje,
        tokenize=False,
        add_generation_prompt=True
    )

    inputs = tokenizer([prompt_formatat], return_tensors="pt").to("cpu")

    outputs = model.generate(
        **inputs,
        max_new_tokens=1500,
        do_sample=False
    )

    prompt_length = inputs.input_ids.shape[1]
    generated_tokens = outputs[0][prompt_length:]
    rezultat_text = tokenizer.decode(generated_tokens, skip_special_tokens=True)

    # Curatare de siguranta daca modelul adauga caractere inutile
    text_curat = rezultat_text.strip()
    if text_curat.startswith("```json"):
        text_curat = text_curat[7:]
    if text_curat.endswith("```"):
        text_curat = text_curat[:-3]

    return text_curat.strip()


if __name__ == "__main__":
    print("🧠 Generam scriptul local pentru test...")
    rezultat = proceseaza_text("Satelitii artificiali ai Pamantului")

    print("\n=== SCRIPT GENERAT LOCAL (CPU) ===")
    print(rezultat)