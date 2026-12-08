import random

secret_number = random.randint(0,1000)
INTENTOS_PERMITIDOS = 5
intentos_usuario = 1

print(
"""
+================================+
| ¡Bienvenido a mi juego, muggle!|
| Introduce un número entero     |
| y adivina qué número he        |
| elegido para ti.               |
|¿Cuál es el número secreto?     |
+================================+
""")

numero = int(input("Introduce 0 para terminar, introduce un Numero: "))

while numero != secret_number:
    if intentos_usuario < INTENTOS_PERMITIDOS:
        if numero != secret_number:
            print("¡Ja, ja! ¡Estás atrapado en mi bucle!")
            print(f"Te quedan {INTENTOS_PERMITIDOS-intentos_usuario} intentos")
            intentos_usuario +=1

            if numero < secret_number: print("CERCA PERO EL NUMERO ES MENOR AL numero magico")
            else: print("BASTANTE LEJOS. EL NUMERO ES MAYOR AL numero magico")

        numero = int(input("Intentalo de nuevo: "))
    else:
        print("Numero de intentos permitidos alcanzado. Te quedaras para siempre en mi Bucle.")
        print(f"El numero es: {secret_number}")
        exit()


print(f"""\n¡Bien hecho, muggle! Eres libre ahora.
    Lo has hecho en {intentos_usuario} intentos. Felicidades!!
      """)
