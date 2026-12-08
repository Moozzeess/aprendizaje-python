"""
numero1 = float(input("Numero 1: "))
operador = input("Operacion (+ - * / % //): ")
numero2 = float(input("Numero 2: "))

match operador:
    case "+": resultado = numero1 + numero2
    case "-": resultado = numero1 - numero2
    case "*": resultado = numero1 * numero2
    case "/":
        if numero2 != 0: resultado = numero1 / numero2
        else: print("Error. Division por 0")
        exit()
    case "%":  resultado = numero1 % numero2
    case "//": resultado = numero1 // numero2

print(f"El resultado de {numero1} {operador} {numero2} = {resultado:.2f}")
"""

mes = int(input("Introduce tu mes de nacimiento: "))
estacion = ""
match mes:
    case 11|12|1: estacion = "INVIERNO"
    case 2|3|4: estacion = "PRIMAVERA"
    case 5|6|7: estacion = "VERANO"
    case 8|9|10: estacion = "OTOÑO"

print(f"Naciste en {estacion}")