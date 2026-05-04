nombre_jugador = input("Dime tu nombre de jugador: ")
print("Bienvenido", nombre_jugador)

print("""
Te despiertas en una sala metálica fría y oscura...

Una luz roja parpadea en el techo y escuchas un pitido constante.
De repente, una voz robótica suena por los altavoces:

"Bienvenido al experimento. Tienes 10 minutos para escapar... o morirás."

Miras a tu alrededor:
- Hay una puerta blindada con un teclado numérico.
- Una mesa con varios objetos extraños.
- Y en la pared... un cableado conectado a una bomba 

El temporizador marca: 09:59... 09:58...

El corazón te late con fuerza.
No hay tiempo que perder.

¿Qué haces?
""")

opcion = input("Dime una opción de estas 3 \n1. Examinar objetos de la mesa\n2. Intentar abrir la puerta con el teclado\n3. Acercarte a la bomba\n")

if opcion == "1":
    print("Has encontrado un papel con un código, además de un cuchillo y una linterna")
    codigo = input("Escribe el código que has encontrado: ")
    
    if codigo == "1234":
        print("El código es correcto, puedes avanzar")
        print("La puerta se abre... pero hay un guardia")
        print("¿Qué haces?\n1. Luchas con el cuchillo\n2. Te escondes\n3. Hablas con él")
        
        decision = input("Dime qué haces: ")
        
        if decision == "1":
            print("Intentas luchar contra él y pierdes")
            print("Has perdido,", nombre_jugador)
            
        elif decision == "2":
            print("Te has escondido y has conseguido librarte del guardia")
            print("¡Has escapado! Enhorabuena,", nombre_jugador)
            
        elif decision == "3":
            print("Os lleváis bien, pero te traiciona cuando te das la vuelta")
            print("Has perdido,", nombre_jugador)
    
    else:
        print("Te has confundido y la bomba ha explotado")
        print("Has perdido,", nombre_jugador)

elif opcion == "2":
    print("Intentas abrir la puerta...\nEl sistema dice:\nTienes dos intentos antes de activar la alarma")
    
    puerta = input("Dime un código para abrirla: ")
    
    if puerta == "1234":
        print("Has abierto la puerta y has ganado,", nombre_jugador)
    else:
        print("Código incorrecto, la bomba explota 💣")
        print("Has perdido,", nombre_jugador)

elif opcion == "3":
    print("Te acercas y tienes 3 cables:\n1. Rojo\n2. Negro\n3. Azul")
    
    cortar = input("Corta un cable de esos 3: ")
    
    if cortar == "1":
        print("Cable incorrecto")
        print("Has perdido,", nombre_jugador)
        
    elif cortar == "2":
        print("Has acertado, has conseguido escapar con mucha suerte")
        print("¡Has ganado,", nombre_jugador, "!")
        
    else:
        print("Has perdido,", nombre_jugador)

else:
    print("Opción no válida")