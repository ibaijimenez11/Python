# ==============================
# JUEGO DEL AHORCADO - COMPLETO
# ==============================

import os

# ----------- FUNCIONES ASCII -----------

def pintarBanner(tipo):
    if tipo == "inicio":
        print("""
  _    _                                         _           
 | |  | |                                       | |          
 | |__| | __ _ _ __   __ _ _ __ ___   __ _ _ __ | | ___  ___ 
 |  __  |/ _` | '_ \ / _` | '_ ` _ \ / _` | '_ \| |/ _ \/ __|
 | |  | | (_| | | | | (_| | | | | | | (_| | | | | |  __/\__ \
 |_|  |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|_|\___||___/
                      __/ |                                
                     |___/                                 
        """)
    elif tipo == "ganador1":
        print("""
   GANADOR: USUARIO 1
   _______
  |       |
  |   X   |
  |  /|\  |
  |  / \  |
  |
=========
        """)
    elif tipo == "ganador2":
        print("""
   GANADOR: USUARIO 2
    \o/
     |
    / \
  ¡FELICIDADES!
        """)

# ----------- AHORCADO -----------

def pintarAhorcado(numFallos):
    estados = [
        "",
        "\n  O",
        "\n  O\n  |",
        "\n  O\n /|",
        "\n  O\n /|\\",
        "\n  O\n /|\\\n /",
        "\n  O\n /|\\\n / \\",
    ]
    print(estados[numFallos])

# ----------- ESTADO -----------

def mostrarEstadoPartida(palabra, letras_acertadas, intentos, letras_usadas, fallos):
    print("\nPalabra:")
    resultado = ""
    for letra in palabra:
        if letra in letras_acertadas:
            resultado += letra + " "
        else:
            resultado += "_ "
    print(resultado)

    print(f"Intentos: {intentos}")
    print(f"Letras usadas: {', '.join(letras_usadas)}")
    print("Ahorcado:")
    pintarAhorcado(fallos)

# ----------- PEDIR INTENTO -----------

def pedirIntento():
    while True:
        letra = input("Introduce una letra: ").upper()
        if len(letra) == 1 and letra.isalpha():
            return letra
        print("Error: introduce solo UNA letra válida.")

# ----------- LIMPIAR PANTALLA -----------

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

# ----------- PROGRAMA PRINCIPAL -----------

def main():
    limpiar()
    pintarBanner("inicio")

    print("1. Introducir nombre Usuario 1")
    print("2. Introducir nombre Usuario 2")
    print("3. Comenzar juego")

    usuario1 = "Usuario1"
    usuario2 = "Usuario2"

    while True:
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            usuario1 = input("Nombre Usuario 1: ") or "Usuario1"
        elif opcion == "2":
            usuario2 = input("Nombre Usuario 2: ") or "Usuario2"
        elif opcion == "3":
            break
        else:
            print("Opción no válida")

    print(f"\nJugadores: {usuario1} vs {usuario2}\n")

    # Usuario 1 introduce palabra
    palabra = input(f"{usuario1}, introduce la palabra: ").upper()
    limpiar()

    letras_acertadas = []
    letras_usadas = []
    intentos = 0
    fallos = 0
    max_fallos = 6

    # BUCLE PRINCIPAL
    while True:
        mostrarEstadoPartida(palabra, letras_acertadas, intentos, letras_usadas, fallos)

        letra = pedirIntento()
        intentos += 1

        if letra in letras_usadas:
            print("Ya usaste esa letra.")
            continue

        letras_usadas.append(letra)

        if letra in palabra:
            letras_acertadas.append(letra)
        else:
            fallos += 1

        # Comprobar victoria usuario 2
        if all(l in letras_acertadas for l in palabra):
            limpiar()
            mostrarEstadoPartida(palabra, letras_acertadas, intentos, letras_usadas, fallos)
            pintarBanner("ganador2")
            break

        # Comprobar derrota
        if fallos >= max_fallos:
            limpiar()
            print(f"La palabra era: {palabra}")
            pintarAhorcado(fallos)
            pintarBanner("ganador1")
            break

# ----------- EJECUCIÓN -----------

if __name__ == "__main__":
    main()
