print("Diccionarios en Python")
# Creamos un diccionario 
persona = {
    'nombre': 'Oscar',
    'edad': 22,
    'ciudad' : 'Mexico',
    'estado_civil' : 'Soltero'
}
print(f"El diccionario es: {persona}")
"""
# Acceder a los elementos del diccionario
print(f"El Nombre : {persona['nombre']}")
print(f"La edad : {persona['edad']}")
print(f"La ciudad : {persona['ciudad']}")
print(f"El estado civil : {persona['estado_civil']}")

"""
# Metodos de diciconario
print(f"Metodo get (diccionario.get('etiqueta')): {persona.get('nombre')}")

# Modificar un valor
persona['edad'] = 23
print(f"Modificacion de edad: {persona.get('edad')}\n")

# Agregar un nuevo valor
persona['profesion'] = 'ingeniero'
print(f"El nuevo diccionario es: {persona}\n")

# eliminar un elemento del diccionario
del persona['profesion']
print(f"Eliminando de diccionario con metodo del: {persona}")

persona.pop('estado_civil')
print(f"Eliminando diccionario con metodo pop: {persona}")


# Iteracion de los elementos de un diccionario  se maneja como tuplas (llave, valor)
#unpacking entre llave y valor
print("\nObtener llave, valor con el metodo .items")
for llave, valor in persona.items():
    print(f"Llave: {llave}, Valor: {valor}")

# Obtener valores
print("\nObtener solo llaves con el metodo .values")
for valor in persona.values():
    print(f"Valor: {valor}")

print("\nObtener solo llaves con el metodo .keys")
# Obtener llaves
for llave in persona.keys():
    print(f"Llave: {llave}")