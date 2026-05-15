import os
import os
import torch
from dotenv import load_dotenv
from openai import OpenAI
from transformers import T5Tokenizer, T5ForConditionalGeneration

load_dotenv(override=True)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
model_local_procesare = os.getenv("MODEL_LOCAL")
tokenizer = T5Tokenizer.from_pretrained(model_local_procesare)
model = T5ForConditionalGeneration.from_pretrained(model_local_procesare)

def trunchiaza_local(user_input:str=""):
    return "Vorbeste despre CS1.6"


def modereaza_continut(user_input: str = ""):
    if not user_input or user_input.strip() == "":
        raise ValueError("Input gol primit de la user")

    prompt_sablon = os.getenv("PROMPT_MODERARE")

    if not prompt_sablon:
        raise ValueError("Nu am găsit variabila PROMPT_MODERARE în fișierul .env!")

    prompt_final = prompt_sablon.replace("[USER_INPUT_PLACEHOLDER]", user_input.strip())

    decizie_response = client.responses.create(
        model="gpt-5.4-mini",
        input=prompt_final,
        store=False,
    )

    status = decizie_response.output_text.strip().upper()

    if "RESPINS" in status:
        return "Prompt-ul a fost respins. Conținut interzis."

    return "OK"
def trunchiaza_text(text:str=""):
    if not text or text.strip() == "":
        raise ValueError("Input gol primit de la user")
    prompt_complet = f"""Ai textul primite de la user,trunchiaza acest text pana la maxim 3000 de caractere
                       TEXT_USER_DE_PROCESAT:
                        <TEXT_USER>
                        {text.strip()}
                        </TEXT_USER>
                       """
    try:
        response = client.responses.create(
            model="gpt-5.4-mini",
            input=prompt_complet,
            store=True,
        )
        return response.output_text
    except Exception as e:
        print(f'A puscat openAI din cauza exceptiei {e}')
        return trunchiaza_local(user_input=text)
def proceseaza_local(user_input:str=""):
    if len(user_input) > 3000:
        user_input = trunchiaza_text(user_input)

    input_t5 = f"segment and script: {user_input.strip()}"

    inputs = tokenizer(input_t5, return_tensors="pt", max_length=512, truncation=True)
    inputs = {k: v.to(model.device) for k, v in inputs.items()}

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_length=300,
            num_beams=4,
            repetition_penalty=1.2
        )

    t5_output = tokenizer.decode(outputs[0], skip_special_tokens=True)

    print("Răspuns generat cu succes de T5 local!")
    return t5_output
def proceseaza_text(user_input: str = ""):
    if not user_input or user_input.strip() == "":
        raise ValueError("Input gol primit de la user")
    moderare = modereaza_continut(user_input)
    print(f"Rezultatul dupa moderare {moderare}")
    if "Respins" in moderare or "respins" in moderare:
        raise ValueError("CONTINUTUL INCALCA POLITICILE NOASTRE DE BRAIN ROT")
    if len(user_input) > 3000:
        user_input = trunchiaza_text()
    try:
            sablon_prompt = """Esti un asistent specializat in crearea de scripturi pentru videoclipuri.
            Task-ul tau este sa primesti un text Brut si sa il transformi intr-o structura JSON cu 5-8 scene.
        
            REGULI STRICTE:
            1. Raspunde DOAR cu JSON valid.
            2. Nu adauga text in plus (fara saluturi, fara explicatii).
            3. NU folosi marcaje de cod de tipul ```json sau ```. Intoarce textul JSON pur.
            4. NU umbla la duration, las-o pe zero.
        
            Structura JSON obligatorie pe care trebuie sa o respecti:
            {
                "titlu": "Titlul videoclipului",
                "scenes": [
                    {
                        "scene_number": 1,
                        "script": "Descrierea vizuala a scenei",
                        "on_screen_text": "Textul care apare pe ecran",
                        "keyword": "Cuvant cheie principal",
                        "audio_path": "",
                        "duration": 0.0
                    }
                ]
            }
        
            TEXT_USER_DE_PROCESAT:
            <TEXT_USER>
            [USER_INPUT_TEXT]
            </TEXT_USER>"""

            prompt_complet = sablon_prompt.replace("[USER_INPUT_TEXT]", user_input.strip())

            response = client.responses.create(
                model="gpt-5.4-mini",
                input=prompt_complet,
                store=True,
            )
            return response.output_text
    except Exception as e:
        print(f" OpenAI a pușcat ({e}). Redirecționez pe T5-Base local...")
        return proceseaza_local(user_input)
print(proceseaza_text("Dacia logan"))