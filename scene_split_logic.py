import json

from transformers import T5Tokenizer, T5ForConditionalGeneration

# Încărcăm modelul de bază (înainte de fine-tuning-ul tău)
model_name = "t5-small"
tokenizer = T5Tokenizer.from_pretrained(model_name)
model = T5ForConditionalGeneration.from_pretrained(model_name)


def segment_text(input_text,min_scenes=5,max_scenes=8):
    # Adăugăm prefixul pe care modelul l-a învățat (sau îl va învăța)
    input_text = f"segment and script into miminum {min_scenes} and maximum {max_scenes} scenes: " + input_text

    inputs = tokenizer.encode(input_text, return_tensors="pt", max_length=512, truncation=True)
    outputs = model.generate(inputs, max_length=150, num_beams=4, early_stopping=True)

    return tokenizer.decode(outputs[0], skip_special_tokens=True)


# Exemplu de rulare
text_brut = "Aici pui un text lung despre orice..."
print(segment_text(text_brut))


def generate_scene_segments(raw_text, model, tokenizer):
    # 1. Modelul tău (fine-tunat) procesează textul
    # Aici presupunem că modelul scoate textul cu separatori '###'
    processed_text = model.generate(raw_text)

    raw_scenes = processed_text.split("###")

    final_scenes = []
    for i, scene_content in enumerate(raw_scenes):
        # 2. Extracție logică (poți folosi tehnici de NLP clasic sau tot modelul)
        scene_data = {
            "scene_number": i + 1,
            "script": scene_content.strip(),
            "on_screen_text": extract_main_idea(scene_content),  # Scurtăm textul pentru ecran
            "keyword": extract_keyword(scene_content),  # Folosim BERT pentru entități/keywords
            "audio_path": f"assets/audio/s{i + 1}.mp3",
            "duration": 0  # Va fi completat de modulul Audio al colegului tău
        }
        final_scenes.append(scene_data)

    return final_scenes