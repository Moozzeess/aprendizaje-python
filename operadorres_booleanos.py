# Conversion de datos booleanos
# 
# Falsy: Indica un valor Falso
    #   cero (int/float)
    #   String vacio 
    #   Lista vacia []
    #   None
    #   False

#Truthy: Indica un valor Verdadero siempre y cuando una cosa exista
    #   un valor distinto a cero (1,5,-50,3.1416,)
    #   String. No confundir la cadena "True/False" con el valor True/False. Las comillas hacen la diferecnia  
    #   Lista con datos [1,0,3.15]
    #   True

# Valores numericos
print("\nValores bool con datos numericos. Int y float respectivamente")
print(bool(0))      # False
print(bool(0.0))    # False

print(bool(45))     # True
print(bool(5.5))    # True

# Texto (String)
print("\nValores bool con String")
print(bool(""))     # Cadena vacia = False
print(bool("Algo")) # Cadena llena = True

# Listas
print("\nValores bool con listas")
print(bool([]))     # False
print(bool([1,2]))  # True

print("\n\t"+"-"*4+"Evaluar el contenido booleano"+"-"*4)
respuesta = True
print(respuesta)
es_verdad = bool(respuesta)
print(f"El valor es: {es_verdad}")