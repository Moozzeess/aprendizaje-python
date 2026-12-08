frutas = ['Kiwi','Fresa','Mango', 'Naranja','Pitaya']
print("La lista de frutas original es: ",frutas)

#Imprimir orden de lista
print(f" EL VALOR DEL INCIDE 0 ES: {frutas[0]}")
print(f" EL VALOR DEL INCIDE 1 ES: {frutas[0]}")

#imprimir elelemtos desde el final
print(f" EL VALOR DEL INCIDE -1 ES: {frutas[-1]}")
print(f" EL VALOR DEL INCIDE -2 ES: {frutas[-2]}")

#Metodo append: agrega un elemento al final de la lista
# append(argumento) tambien permite insertar datos si la lista esta vacia

frutas.append('Pera')
print(frutas, " -> SE AGREGO 'Pera' a la lista")
frutas.append('Tuna')
print(frutas, " -> SE AGREGO 'Tuna' a la lista")

# Metodo insert(indice, elemento): Permite insetar un dato en una posicion especifica
frutas.insert(5,'Lima')
print(frutas, " -> Se agrego 'Lima' en la posicion 5")
frutas.insert(1,'Aguacate')
print(frutas, " -> Se agrego 'Aguacate' en la posicion 1")


# Metodo remove: elimina el primer elemento 
frutas.remove('Lima')
print(frutas, " -> Se elimino 'Lima' de la lista usando remove")
frutas.remove('Aguacate')
print(frutas, " -> Se elimino 'Aguacate' de la lista usando remove")


# METODO del para eliminar el elemento
del frutas[5]
print(frutas, " -> Se elimino el elemento en la posicion 5 usando 'del'")

# Metodo pop(indice): Elimina y devuelve el elemento de la posicion especifica de la lista
frutas.pop(3)
print(frutas," -> Se elimino el elemento en la posicion 3 usando 'pop'")


#Metodo sort> ordena los elementos de la lista en orden ascendente
frutas.sort()
print(frutas, " -> Orden de lista con sort")

frutas.reverse()
print(frutas, " -> Orden de lista con reverse")


# Metodo de una sublista
sub_lista_frutas = frutas[0:2]
print(sub_lista_frutas, " -> SubLista de frutas de la posicion 0 hasta la posicion 2")
sub_lista = frutas[3:5]
print(sub_lista, " -> SubLista de frutas de la posicion 3 hasta la posicion 5")

# Longitud de lista
print(f"la longitud de la lista es: {len(frutas)}")

# Listas de comprensión 
# nueva_lista = [expresion for elemento in secuencia if condition]
# nueva_lista = [exprecion FOR elemento IN secuencia]

numeros = [1,2,3,40]
print("Nueva lista numeros: ",numeros)
cuadrados = [x**2 for x in numeros] # 1,4,9,1600
print("Operaciones de cuadrados de la lista 'numeros: '",cuadrados)

