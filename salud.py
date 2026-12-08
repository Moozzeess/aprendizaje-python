nombre = input("Introduce tu nombre: ")
pasos_caminados = int(input ("Introduce la cantidad de pasos dados ene l dia: "))

META_PASOS_DIARIO = 10000
CALORIAS_POR_PASO = 0.04

calorias_quemadas = pasos_caminados * CALORIAS_POR_PASO

meta_alcanzada = pasos_caminados >= META_PASOS_DIARIO

if meta_alcanzada:
    print('Se ha cubierto la meta diaria dfe pasos. Felicidades')
elif pasos_caminados >= 5000:
    print("Vas por buen camino. Pero aun te falta la mitad de recorrido")
else:
    print("No se ha cumplido con la meta diaria de pasos. Vuelve a intentarlo. Tu puedes")

print(f"Haz alcanzado quemar {calorias_quemadas}kCal")