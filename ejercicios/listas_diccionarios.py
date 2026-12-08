personas = [
    {
        'Nombre' : 'Regina',
        'Apellido' : 'Flores',
        'edad' : 22
    }, {
        'Nombre' : 'Moises',
        'Apellido' : 'Garcia',
        'edad' : 25
    }
]

print(personas)

print(personas[0])
print(personas[1])

print(f"""Nombre: {personas[0].get('Nombre')}""")
print(f"""Nombre: {personas[1].get('Nombre')}""")


for contador, persona in enumerate(personas):
    print(f"{contador}.- Perssona: {personas}")
    print(f"Detalles: Nombre:{persona.get('Nombre')}\nApellido: {persona.get('Apellido')}")