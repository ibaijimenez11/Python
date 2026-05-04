#1era parte
palabra = input("Dime una palabra de 5 letras")
print(palabra[0])
print(palabra[1])
print(palabra[2])
print(palabra[3])
print(palabra[4])

#2nda parte
nombre = input("Dime túi nombre")
primer_apellido  = input("Dime tú primer apellido")
segundo_apellido = input("Dime tú segundo apellido")
print(nombre.lower() +  primer_apellido.lower() + segundo_apellido.lower())
print(nombre.upper() +  primer_apellido.upper() + segundo_apellido.upper())
print(nombre.upper()[0] + primer_apellido.upper()[0] + segundo_apellido.upper()[0])

#3era parte
texto = input("Introduce un texto")
numero_caracteres = len(texto)
print(texto + "tiene" + str(numero_caracteres) + "letras")
