from random import randint

nombre = input("Introduce tu nombre: ")
apellido = input("Introduce tu apellido: ")
anio_nacimiento = input("Introduce tu año de nacimineto (YYYY): ")

nombre = nombre.strip().upper()[0:2]
apellido = apellido.upper()[0:2]
anio_nacimiento = anio_nacimiento.strip()[2:]


numero = randint(1000,9999)

id_unico = f'{nombre}{apellido}{anio_nacimiento}{numero}'

print(f"""
\tEl id generado es:
\t\t {id_unico}
\tFelicidades
"""
)