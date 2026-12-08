agenda = {
    'Oscar' : {
        'telefono' : 5545429473,
        'email' : 'oscar@mail.com',
        'direccion' : 'calle 32'
    },

    'Maria' : {
        'telefono' : 55102030,
        'email' : 'maria@mail.com',
        'direccion' : 'calle 50'
    },

    'Pedro' : {
        'telefono' : 55123456,
        'email' : 'pedro@mail.com',
        'direccion' : 'calle 14'
    },
}

# Acceder a la informacion
print(f"""Informacion del contacto Oscar
    Telefono: {agenda['Oscar']['telefono']}
    Email: {agenda['Oscar']['email']}""")

# Agregar nuevo contacto
agenda['Moises']={
    'telefono' : 12345678,
    'email' : 'moises@mail.com',
    'direccion' : 'calle 45'
}
#print(agenda)

# Eliminar un contacto
#agenda.pop('Moises')
#del agenda['Moises']
#print(agenda)

# Mostrar contactos en la agenda
print("\nContactos")
for nombre, detalles in agenda.items():
    print(f"""
    Nombre: {nombre}
    Telefono: {detalles.get('telefono')}
    Email: {detalles.get('email')}
    Direccion: {detalles.get('direccion')}
    """)