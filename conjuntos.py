print("Los conjuntos se escriben con las llaves {}")

#No se manejan [indices]
mi_conjunto = {15,1,2,220,5,9}
print(mi_conjunto)

# Agregar elementos
mi_conjunto.add('casa')
print(mi_conjunto)

mi_conjunto.remove('casa')
print(mi_conjunto)

for elementos in mi_conjunto:
    print(elementos, end=" ")

print(f"Existe 1000 en el conjunto: {1000 in mi_conjunto}")

a = {1,2,3,5,7,11,13}
b = {1,1,2,3,5,8,13}

#operacion union
union = a | b
print(f"Union a | b : {union}")

# operacion interseccion
interseccion = a & b
print(f"Interseccion a & b : {interseccion}")

diferencia = a - b
print(f"Diferencia a -b : {diferencia}")

