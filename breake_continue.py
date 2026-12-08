"""print("Pares con break: ")
for numero in range(1,10+1):
    if numero %2 == 0:
        print(numero, end = " ")
        break

print("\n\nPares con continue: ")
for numero in range(1,10):
    if numero % 2 ==1:
        continue
    print(numero, end = " ")
"""

# Declarar la variable
cadena = "Hola Mundo"
contador = 0

# Agregar el ciclo for
for vocal in cadena:
    if vocal == 'a' or vocal == 'e' or vocal == 'i' or vocal == 'o' or vocal == 'u':
          contador += 1

# Imprimir la cantidad de vocales encontradas en la cadena
print(contador)