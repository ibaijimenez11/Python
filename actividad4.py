#1era parte
edad = int(input("Dime tu edad"))
if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")
#2nda parte
usuaro1 = input("Dime una palabra en español")


#3era parte
numero = int(input("Dime un número"))
numero2 = int(input("Dime otro númerro"))
print("""
*********Menú***********
1. Suma
2. Resta
3. Multiplicación
4. División
""")
menu = input("Dime una opcion")
if menu == "1":
    print("Resultado", numero + numero2)
elif menu == "2":
    print("Resultado", numero - numero2)
elif menu == "3+":
    print("Resultado", numero * numero2)

elif menu =="4":
    if numero2 != 0:
        print("Resultado", numero / numero2)
    else:
        print("No se puede dividir entre 0")
else: 
    print("No has elegido ninguna de llas 4 opciiones")