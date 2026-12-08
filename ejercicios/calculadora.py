operador_1 = operador_2 = resultado = 0

salir = False

while not salir:
    print(f"""\nOperacion a realizar:
    1. Suma
    2. Resta
    3. Division
    4. Multipliacion
    5. Modulo
    6. Salir    
""")
    opcion = int(input('Opcion: '))

    if opcion == 1:
        operador_1 = float(input("Operador 1: "))
        operador_2 = float(input("Operador 2: "))
        resultado = operador_1 + operador_2
        print(f" {operador_1} + {operador_2} = {resultado:.2f}")


    elif opcion == 2:
        operador_1 = float(input("Operador 1: "))
        operador_2 = float(input("Operador 2: "))
        resultado = operador_1 - operador_2
        print(f" {operador_1} - {operador_2} = {resultado:.2f}")


    elif opcion == 3:
        operador_1 = float(input("Operador 1: "))
        operador_2 = float(input("Operador 2: "))
        resultado = operador_1 / operador_2
        print(f" {operador_1} / {operador_2} = {resultado:.2f}")


    elif opcion == 4:
        operador_1 = float(input("Operador 1: "))
        operador_2 = float(input("Operador 2: "))
        resultado = operador_1 * operador_2
        print(f" {operador_1} * {operador_2} = {resultado:.2f}")

    elif opcion == 5:
        operador_1 = float(input("Operador 1: "))
        operador_2 = float(input("Operador 2: "))
        resultado = operador_1 % operador_2
        print(f" {operador_1} % {operador_2} = {resultado:.2f}")

    elif opcion == 6:
        print("Saliendo...")
        salir = True
        break
    else:
        print("Opcion invalida vuelve a intentarlo.")







"""
suma = operador_1 + operador_2
resta = operador_1 + operador_2
producto = operador_1 * operador_2

if operador_2 != 0 :
    division = operador_1/operador_2
else: print(ZeroDivisionError)
"""