print('*** Bienvenidos al sistema bancario ***')

salir_sistema = input('Deseas salir del sistema (Si/No): '
                      ).strip().lower()=='si'

if not salir_sistema:
    print("Continuamos dentro del sistema")

else:
    print("Saliendo del sistema.")
