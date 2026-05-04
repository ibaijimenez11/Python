for azul in range(0,7):
    for rojo in range(0,7):
        if rojo >= azul:
            print(azul,"|", rojo, end="   ")
        if rojo == 6:
            print("\n")    