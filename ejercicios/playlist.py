print("Lista de reproduccion")

def menu():
    print("""
    1. Introducir nueva cancion
    2. Ver Lista de reproduccion
    3. Borrar cancion
    0. Salir
    """)

menu()
lista_reproduccion = []
contador = 0
opcion = int(input("Introduce una opcion: "))

while opcion != 0:
   match opcion:
        case 1:
            cancion = input("NOMBRE de la cancion: ")
            lista_reproduccion.append(cancion)
            print(f"Se agrego {cancion} a la lista con Exito")

        case 2:
            lista_reproduccion.sort()
            for cancion in lista_reproduccion:
                contador +=1
                print(f"{contador}.- {cancion}")
            print(f"La lista tiene {len(lista_reproduccion)} canciones")

        case 3:
            print(lista_reproduccion)
            cancion_eliminada = int(input("NUMERO de cancion a eliminar: "))
            lista_reproduccion.pop(cancion_eliminada-1)
            print(lista_reproduccion)

   menu()
   opcion = int(input("Introduce una opcion del menu: "))