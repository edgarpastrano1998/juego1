import random

def jugar_ahorcado():
    lista_palabras = ['casa', 'perro', 'gato', 'computadora', 'elefante', 'teclado']
    palabra_secreta = random.choice(lista_palabras).upper()
    letras_adivinadas = []
    intentos = 6

    print("¡BIENVENIDO AL JUEGO DEL AHORCADO! 🤠")
    print("Adivina la palabra. Tienes 6 intentos.")

    while intentos > 0:
        palabra_mostrada = ""
        for letra in palabra_secreta:
            if letra in letras_adivinadas:
                palabra_mostrada += letra + " "
            else:
                palabra_mostrada += "_ "
        
        print("\nPalabra:", palabra_mostrada)
        
        if "_ " not in palabra_mostrada:
            print("\n¡Felicidades, adivinaste la palabra! 🎉")
            break

        print(f"Te quedan {intentos} intentos.")
        print("Letras adivinadas:", ", ".join(letras_adivinadas))
        
        letra = input("Ingresa una letra: ").upper()

        if len(letra) != 1 or not letra.isalpha():
            print("Por favor, ingresa una sola letra válida.")
            continue
            
        if letra in letras_adivinadas:
            print(f"Ya adivinaste la letra '{letra}'. Intenta con otra.")
            continue

        if letra in palabra_secreta:
            letras_adivinadas.append(letra)
            print(f"¡Muy bien! La letra '{letra}' está en la palabra. ✅")
        else:
            intentos -= 1
            print(f"Lo siento, la letra '{letra}' no está en la palabra. ❌")

    if intentos == 0:
        print("\n¡Juego terminado! Te quedaste sin intentos. 💀")
        print(f"La palabra secreta era: {palabra_secreta}")

jugar_ahorcado()