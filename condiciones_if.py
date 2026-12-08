try:
    edad = int(input("Introduce tu edad: "))
    
    if edad < 13:
        print("Eres un escuincle")
    elif edad <=17:
        print("Eres un adolescente")
    elif edad <= 25:
        print("Eres adulto joven.")
    elif edad <= 45:
        print("Eres un adulto")
    else:
        print("Eres veijo")
except: print("Error al procesar dato. Introduce un numero entero")


print("-"*4+"Numeros positivos"+"-"*4)
try:
    numero = int(input("Introduce un numero: "))

    if numero > 0:
        print("Es positivo")
    elif numero < 0:
        print("Es negativo")
    else:
        print("Es cero")

except: 
    print("Error al procesar dato. Introduce un numero entero")
