# Ejercicio de sistema de envios

NACIONAL = 10
INTERNACIONAL = 20

destino = input("Introduce el destino (Nacional/Internacional): ").lower().split()
peso = float(input("Peso (kilogramos) de paquete: "))

if destino == 'nacional':
    costo = NACIONAL * peso
elif destino == 'internacional':
    costo = INTERNACIONAL * peso
else:
    print("Opcion no encontrada. Intentar nuevamente.")

print(f"El costo del envio del paquete es: {costo:.2f}")