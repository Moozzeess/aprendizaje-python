print("***  Sistema de inventario   ***")

inventario = []

def agregar_productos():
    numero_productos = int(input("\nCantidad de productos por agregar: "))

    for indice in range(numero_productos):
        print(f"Producto {indice+1}")
        nombre = input('Nombre: ')
        precio = float(input('Precio: '))
        cantidad = int(input('Cantidad: '))

        producto = {
            'id': len(inventario)+1,
            'nombre' : nombre,
            'precio' : precio,
            'cantidad' : cantidad
            }

        inventario.append(producto)
    print(f"Se han agregado {numero_productos} al inventario correctamente.\n")

def encontrar_producto():
    id = int(input("ID producto a encontrar: "))
    producto_encontrado = None
    for producto in inventario:
        if producto.get('id') == id:
            producto_encontrado = producto
            break

    if producto_encontrado is not None:
        print("Informacion de producto.")
        print(f"""  Nombre: {producto_encontrado.get('nombre')}
    Precio: {producto_encontrado.get('precio')}
    Cantidad: {producto_encontrado.get('cantidad')}
    """)
    else: 
        print(f'No se encontro el producto con id: {id}\n')
    
    return producto_encontrado

def mostrar_inventario():
    for producto in inventario:
        print(f"""\n
    ID: {producto.get('id')}
        Nombre: {producto.get('nombre')}
        Precio: {producto.get('precio'):.2f}
        Cantidad: {producto.get('cantidad')}
""")
    print(f"Total de productos en inventario: {len(inventario)}\n")

def eliminar_producto():
        producto = encontrar_producto()
        if producto is not None:
            inventario.remove(producto)
            print(f"Se ha eliminado el producto correctamente.")
        mostrar_inventario()
        return

def menu():
    print(f""" Menu de inventario:
    1. Mostrar inventario
    2. Agregar productos al inventario
    3. Encontrar un producto
    4. Eliminar producto del inventario
    0. Salir""")

opcion = -1

while opcion != 0:
    try:
        menu()
        opcion = int(input('Operacion: '))

        match opcion:
            case 1:
                mostrar_inventario()
            case 2: 
                agregar_productos()
            case 3:
                encontrar_producto()
            case 4:
                eliminar_producto()
            case 0:
                break
            case _:
                print('Opcion fuera de rango.')
        
    except ValueError:
        print('Opcion invalida. Intentalo nuevamente.\n')