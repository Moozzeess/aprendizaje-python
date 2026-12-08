# cadena texto[inicio : fin : paso]
# inicio: Donde comienza el corte (inclido)
# fin : Donde termina (no incluido)
# paso Saltos (por defecto es 1)

texto = "PROGRAMACION"

#Basico [inicio:fin]
print (texto[0:4]) #PROG

#Atajo desde el inicio [:fin]
print (texto[:4]) #Asume inicio 0 PROG

# Atajo hasta el final [inicio:] CION
print(texto[8:])

# Indices negativos 
print(texto[-4:]) #CION

#PASOS [::paso] (Invertir cadena)
print(texto[::-1]) #NOICAMARGORP