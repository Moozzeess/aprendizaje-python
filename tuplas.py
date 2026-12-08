mi_tupla = (None,1,2,3,"pencil")
print(mi_tupla)

#una tupla no es modificable
print(mi_tupla[4])
print(mi_tupla[3])
print(mi_tupla[2])
print(mi_tupla[1])
print(mi_tupla[0])


for elelemtos in mi_tupla:
    print(elelemtos, end=" ")

#crear coordenadas
coordenada = (0,5)
print(f"\nCoordenada en x: {coordenada[0]} \ncoordenada en y: {coordenada[1]}")

# tupla unitaria
tupla_unitaroa = 0,
print(tupla_unitaroa)

#tupla anidada
tupla_anidada = (1, (2,3), (4,5,6))
print(tupla_anidada)


# desempaquetado de tuplas
print("DESEMPAQUETADO DE TUPLAS")
producto = ('ID001', 'Pantalon', 40.50)

id, descripcion, precio = producto
print(f"Tupla completa:{producto}")
print(f"""Id Producto: {id} 
      Descripcion: {descripcion} 
      Precio:{precio}""")



print("COMBINACION DE LISTAS Y  TUPLAS")

carrito = [
    ('A001','CAMISA',45.0),
    ('A002','PANTALON',85.5),
    ('A003','GORRA',120.5)
]

#IMPRIMIR LA INFOMRACION 
precio_total = 0
print('productos: ')
for elemento in carrito:
#    print(elemento)
    id,descripcion,precio = elemento
    print(f"    ID: {id}, Descripcion: {descripcion}, Precio: {precio}")

    precio_total += precio
print(f"El precio total es: {precio_total}")