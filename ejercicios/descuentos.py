print("Sistemas de descuento online")   


ticket = float(input("Introduce el monto total de tu compra: "))
es_miembro = input("Cuentas con membresia (Si/No): ").lower().strip() == 'si' #True

if  ticket >= 2000 and es_miembro:
    descuento = ticket*.10
    total_final = ticket-descuento
    print(f"Has obtenido un descuento del 10%. \n \tTotal a pagar:{total_final:.2f}")

elif ticket >= 1000 and es_miembro:
    descuento = ticket*.05
    total_final = ticket-descuento
    print(f"Has obtenido un descuento del 5%. \n \tTotal a pagar:{total_final:.2f}")

else:
    print("No eres candidato a descuento.")
    if not es_miembro and ticket >=1000:
        print("Te invitamos a adquirir una membresia.")
    else:
        print("No cumples con el monto minimo a descuento. Suerte para la proxima")
    print(f"Total a pagar: ${ticket:.2f}")