print("Promedio de calificaciones")

calificaciones = []

numero_calificaciones = int(input("Proporciona el no. a evaluar: "))


for indice in range(numero_calificaciones):
    calificacion = float(input(f"Calificacion {indice+1}: "))
    calificaciones.append(calificacion)

print(f"\n Las calificaciones proporcionadas son: {calificaciones}")

#sum(iterativa) //metodo suma de Python
suma_calificaciones = sum(calificaciones)
promedio = suma_calificaciones/numero_calificaciones

print(f"El promedio es: {promedio:.2f}")