print("Ejercicios python")
""" 
print('\n\tEjercicio 1. solicitar nombre')
    nombre=(input("Introduce tu nombre: "))
    print(f'Ahora estas en la matrix, {nombre}')

print('\n\tEjercicio 2. asigancion de variables')
    decimal = float(input('Primer numero: '))
    entero = int(input('Segundo numeor: '))
    suma = decimal+entero
    print(f'El resultado de la suma es {suma}') 

print('\n\tEjercicio 3. multiplicacion de datos')
    numero_1 = int(input('Ingresa un numero: '))
    numero_2 = int(input('Ingresa otro numero: '))
    suma=numero_1+numero_2
    print(f'El resultado de la suma es: {suma}')
    
    numero_3 = int(input('Ingresa un nuevo numero: '))
    multiplicacion = suma*numero_3
    print(f'El resultado de la multiplicacion es:  {multiplicacion}')

print('\n\tEjercicio 4. Km recorridos por motocicleta')
    km = int(input('Km recorridos: '))
    litros_consumidos = float(input('Litros por combustible gastados: '))
    consumo = km/litros_consumidos
    print(f'El consumo por kilometro es de: {consumo}')

print('\n\tEjercicio 5. Teperatura')
    temperatura_faarenheit = float(input('Ingresa una temperatura expresada en Farenheit: '))
    celcius = (5/9)*(temperatura_faarenheit-32)
    print(f'La temperatua en grados celcius es de: {celcius:.2f}')

import cmath
print('\n\tEjercicio 6. Formula general')
    a = float(input('Ingresa el coeficiente a != 0: '))

    if a !=0:
        b = float(input('Ingresa el coeficiente b: '))
        c = float(input('Ingresa el coeficiente c: '))
        print("La formula general es: x = (-b +- (sqr(b^2-4ac))) / 2a")

        raiz = cmath.sqrt((b*b)-(4*a*c))
        solucion_1 = (-b + raiz) / (2*a)
        solucion_2 = (-b - raiz) / (2*a)

        # Si la parte imaginaria es 0, el número es real
        if solucion_1.imag == 0:
            print(f"\t solucion 1: x1 = {solucion_1.real:.2f}")
            print(f"\t solucion 2: x2 = {solucion_2.real:.2f}")
        else:
            # Si tiene parte imaginaria, Python formatea ambos componentes automáticamente
            print(f"\t solucion 1: x1 = {solucion_1:.2f}")
            print(f"\t solucion 2: x2 = {solucion_2:.2f}")

    else:
        print('a debe ser distinto que cero') 

"""