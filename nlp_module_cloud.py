import requests

URL_SERVER_COLAB = "https://shaggy-swans-poke.loca.lt/generate"


def proceseaza_text(subiect_video):
    date_trimise = {"prompt": subiect_video}

    # Bypass pentru securitatea Localtunnel (foarte important)
    headers = {"Bypass-Tunnel-Reminder": "true"}

    try:
        print(f" Trimit subiectul '{subiect_video}' către serverul Colab (GPU)...")
        print(" Aștept ca LLM-ul de 7B să genereze scenariul complex (durează 20-40 secunde)...")

        raspuns = requests.post(URL_SERVER_COLAB, json=date_trimise, headers=headers, timeout=300)

        if raspuns.status_code == 200:
            date_primite = raspuns.json()
            return date_primite.get("script", "")
        else:
            print(f" Eroare server Colab ({raspuns.status_code}): Te rog să verifici dacă Colab-ul încă rulează.")
            return None

    except Exception as e:
        print(f" Nu m-am putut conecta la Colab. Ai pus link-ul corect din ziua de azi?")
        print(f"Detalii: {e}")
        return None


if __name__ == "__main__":
    # Test scurt să vedem dacă merge tunelul
    print(proceseaza_text("Satelitii artificiali ai Pamantului"))