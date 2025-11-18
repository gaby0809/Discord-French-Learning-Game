import speech_recognition as sr
import random
import time

# ------------------------
# Diccionario de niveles
# ------------------------
niveles = {
    "facil": ["agenda", "ami", "souris"],
    "intermedio": ["ordinateur", "algorithme", "développeur"],
    "dificil": ["réseau neuronal", "apprentissage automatique", "intelligence artificielle"]
}

# ------------------------
# Función para reconocer voz
# ------------------------
def speech(timeout=5, phrase_time_limit=4):
    recog = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Habla ahora...")
        recog.adjust_for_ambient_noise(source, duration=1)  # ruido ambiente
        try:
            audio = recog.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            text = recog.recognize_google(audio, language="fr-FR")  # idioma francés
            return text.lower()
        except sr.WaitTimeoutError:
            print("⏰ No se detectó ninguna voz a tiempo.")
        except sr.UnknownValueError:
            print("❌ No se entendió lo que dijiste.")
        except sr.RequestError:
            print("⚠️ Error al conectar con el servicio de Google.")
        return None

# ------------------------
# Función del juego
# ------------------------
def play_game(level):
    if level not in niveles:
        print("Nivel no válido. Usa: facil, intermedio o dificil.")
        return

    palabras = niveles[level]
    puntaje = 0

    print(f"\n--- Nivel {level.upper()} ---")
    print("Di correctamente las palabras en francés 🎯\n")

    for palabra in palabras:
        print(f"👉 Pronuncia la palabra: {palabra}")
        intentos = 3  # máximo intentos por palabra

        while intentos > 0:
            respuesta = speech()

            if respuesta == palabra.lower():
                print("✅ ¡Correcto!\n")
                puntaje += 1
                break
            else:
                intentos -= 1
                if intentos > 0:
                    print(f"❌ Incorrecto. Te quedan {intentos} intentos.")
                else:
                    print(f"❌ No lograste decir la palabra '{palabra}'.\n")

        time.sleep(1)  # pausa entre palabras

    print(f"\n🎮 Juego terminado. Puntuación final: {puntaje}/{len(palabras)}")

# ------------------------
# Menú principal
# ------------------------
if __name__ == "__main__":
    print("=== Juego de pronunciación en francés ===")
    print("Selecciona un nivel: facil / intermedio / dificil")
    nivel = input("Escribe el nivel: ").strip().lower()
    play_game(nivel)
