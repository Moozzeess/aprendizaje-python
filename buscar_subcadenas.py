# Buscar subacadenas

cadena = "OSOS LOCOS POLACOS RABIOSOS FLACOS OSOS"
indice = cadena.find('OSOS')
print(f"Indice de cadena: {indice}")

# obtener el inidice de la subcadena
indice = cadena.find('polacos')
print(indice)

print("-"*4 + "\tGenerador de Email\t" + "-"*4)

nombre = "Oscar Garcia Mendez"
empresa = "ESCOM IPN"
dominio = ".com.mx"
email = None


nombre1=nombre.lower().replace(" ","_")
dominio_empresa = "@"+empresa.lower().replace(" ",".")+dominio
email = nombre1+dominio_empresa

print(f"Nombre: {nombre}\nEmpresa: {empresa}\nEmail: {email}")
