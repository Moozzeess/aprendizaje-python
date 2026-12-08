#El casting es la trasnformación de un dato a otro tipo

# int()     ->    Convierte a eneteros
# float()   ->    Convierte en decimales
# str()     ->    Convierte un tipo de dato a un String

# Trabajando con cadenas el operador "+" concatena las cadenas
# "5" + "5" = 55
# Si queremos sumar el valor de 5 y 5 se aplica la conversion del tipo de dato

numero = "50"
print(numero+" como String")

numero = int(numero)
suma = numero +numero
print(f"Suma de los numeros: {numero}+{numero}={suma}")




numero1 = "50.802"
print(numero1+" como String")

numero1 = float(numero1)
suma = numero1 +numero1
print(f"Suma de los numeros: {numero1}+{numero1}={suma}")


valor_booleano = False
print("valor como string: " + str(valor_booleano))