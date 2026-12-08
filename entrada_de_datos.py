# Funcion input()

print("-"*4 + "\tGenerador de Email\t" + "-"*4)
nombre = input("Escribe el nombre completo: ")
empresa = input("Escribe la empresa: ")
dominio = input("Escribe el dominio (P.E: .COM.MX): ")
edad = int(input("Introduce tu edad: "))
es_jefe = input("Es jefe (Si/No): ")

#Convertir a booleano la variable es_jefe
es_jefe = es_jefe.lower() == 'si'

nombre1=nombre.lower().replace(" ","_")
dominio_empresa = "@"+empresa.lower().replace(" ","")+dominio
email = nombre1+dominio_empresa

print(f"Nombre: {nombre}\nEmpresa: {empresa}\nEmail: {email}\n")
print(f"Si sumamos 5 a tu edad el resultado es:{edad+5}")
print(f"Es jefe? {es_jefe}")