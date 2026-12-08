suscriptores = set()

def menu():
    print(f""" Menu de conjunto.
1. Agregar suscriptores
2. Eliminar suscriptor
3. Ver suscriptor
0. Salir""")

def lista_suscriptores():
    if not suscriptores:
        print("\nLa lista de suscriptores esta vacia\n")
        return

    print('\nLista de suscriptores:')
    contador =0
    for nombre in suscriptores:
        contador +=1
        print(f"    {contador}.- {nombre}")
    print(f"Cantidad de suscriptores: {len(suscriptores)}\n")

def agregar_suscriptores():
    cantidad_suscrptores = int(input("Introduce la cantidad de suscriptores: "))
    for _ in range(cantidad_suscrptores):
        suscriptores.add(input("Email de suscrptor: "))
    print("\n")

def elimnar_suscriptores():
    lista_suscriptores()
    suscriptor_eliminar = input("\nIntroduce el nombre a eliminar:")
    if suscriptor_eliminar in suscriptores:
        suscriptores.remove(suscriptor_eliminar)
        print(f"Se ha eliminado {suscriptor_eliminar} de la lista.")
    else: 
        print("Usuario no encontrado. Volver a intentar.\n")

menu()
opcion = int(input("Opcion: "))
while opcion !=0:
    match opcion:
        case 1: 
            agregar_suscriptores()
        case 2:
            elimnar_suscriptores()
        case 3:
            lista_suscriptores()
        case 0:
            print("Saliendo...")
            break
    menu()
    opcion = int(input("Introduce 0 para salir. Opcion: "))