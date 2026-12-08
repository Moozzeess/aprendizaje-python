print("Pares e Impares")
numero1 = int(input('Introduce un numero entero: '))
numero2 = int(input(f'Introduce un numero entero mayor o igual que {numero1}: '))

pares = []
impares = []

if numero2 < numero1:
    print(f'¡Le he pedido un número entero mayor o igual que {numero1}!')
    exit()

for numeros in range(numero1,numero2+1):
    if numeros % 2==0:
        pares.append(numeros)
    else:
        impares.append(numeros)

"""
Generar las listas directamente en una sola línea cada una
pares = [n for n in range(numero1, numero2 + 1) if n % 2 == 0]
impares = [n for n in range(numero1, numero2 + 1) if n % 2 != 0]
"""

print(f"Los numeros pares son: {pares}")
print(f"Los numeros impares son: {impares}")