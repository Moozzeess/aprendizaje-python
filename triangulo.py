numero_filas = int(input("Proporciona el numero de filas: "))

for fila in range(1,numero_filas+1):
    espacios_blanco = ' ' * (numero_filas - fila)
    figura = '*' * (2*fila-1)
    print(f"{espacios_blanco}{figura}")

print('\n')

lados = int(input("Proporciona el numero de lados: "))

for cuadrado in range(lados):
    figura_cuadrado = '*' * lados
    print(f"{figura_cuadrado}")