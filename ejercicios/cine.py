print("Sistemas de tarifas de cine")

entrada = 100
descuento =0

edad = int(input("Introduce tu edad: "))
dia_semana = input("Dia de la semana (Lunes, Martes, ...): ").lower().strip()=='miercoles'
es_estudiante = input("Eres estudiante? (Si/No): ").lower()=='si'

if dia_semana:
    descuento = entrada*.2

elif es_estudiante and not 12 > edad > 60:
        descuento=entrada*.3

else:
    if edad <12:
        descuento=entrada*.5

    elif edad >= 60:
        descuento=entrada*.4

    else:
        print("\tNo se a aplicado ningun descuento")

entrada-=descuento

print(f"\tTotal a pagar por la entrada:{entrada:.2f}\n")