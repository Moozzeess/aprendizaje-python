print('*** Sistema de Reserva de Hotel')

nombre = input('Nombre del cliente: ')
dias_estancia = int(input('Dias de estadia: '))
vista_al_mar = input('Con vista al mar (SI/NO): ').strip().lower == 'si'

HABITACION_VISTA_MAR = 150.50
HABITACION_SENCILLA = 190.50

if vista_al_mar:
    costo= HABITACION_VISTA_MAR * dias_estancia
else:
    costo= HABITACION_SENCILLA * dias_estancia

print('------------ Detalles de la reservacion -----------')
print(f"""
Cliente: {nombre}
Dias de estadia: {dias_estancia}
costo a pagar: {costo}
Habitacion con vista al mar: {vista_al_mar}
Excelente estadia. c:  
""")