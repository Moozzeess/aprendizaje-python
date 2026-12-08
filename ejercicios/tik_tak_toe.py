from random import randrange

def display_tablero(tablero):
	print("+-------" * 3,"+", sep="")
	for fila in range(3):
		for columna in range(3):
			print("|   " + str(tablero[fila][columna]) + "   ", end="")
		print("|")
		print("+-------" * 3,"+",sep="")


def enter_movimiento(tablero):
	ok = False	# suposición falsa - la necesitamos para entrar en el bucle
	while not ok:
		movimiento = input("Ingresa tu movimiento: ") 
		ok = len(movimiento) == 1 and movimiento >= '1' and movimiento <= '9' # ¿es valido lo que ingreso el usuario?
		if not ok:
			print("Movimiento erróneo, ingrésalo nuevamente") # no, no lo es. ingrésalo nuevamente
			continue
		movimiento = int(movimiento) - 1 	# numero de la celda, del 0 al 8
		fila = movimiento // 3 	# fila de la celda
		columna = movimiento % 3		# Columna de la celda
		selecto = tablero[fila][columna]	# marca el cuadro elegido
		ok = selecto not in ['O','X'] 
		if not ok:	# esta ocupado, ingresa una posición nuevamente
			print("¡Cuadro ocupado, ingresa nuevamente!")
			continue
	tablero[fila][columna] = 'O' 	# columnaocar '0' al cuadro seleccionado


def make_list_of_casilla_libre_fields(tablero):
	casilla_libre = []	# la lista esta vacía inicialmente
	for fila in range(3): # itera a través de las filas
		for columna in range(3): # iitera a través de las columnaumnas
			if tablero[fila][columna] not in ['O','X']: # ¿Está la celda libre?
				casilla_libre.append((fila,columna)) # si, agrega una nueva tupla a la lista
	return casilla_libre


def victory_for(tablero,sgn):
	if sgn == "X":	# ¿Estamos buscando X?
		who = 'me'	# Si, es la maquina
	elif sgn == "O": # ... ¿o estamos buscando O?
		who = 'you'	# Si, es el usuario
	else:
		who = None	# ¡No debemos de caer aquí!
	cross1 = cross2 = True  # para las diagonales
	for rc in range(3):
		if tablero[rc][0] == sgn and tablero[rc][1] == sgn and tablero[rc][2] == sgn:	# check fila rc
			return who
		if tablero[0][rc] == sgn and tablero[1][rc] == sgn and tablero[2][rc] == sgn: # check columnaumn rc
			return who
		if tablero[rc][rc] != sgn: # revisar la primer diagonal
			cross1 = False
		if tablero[2 - rc][2 - rc] != sgn: # revisar la segunda diagonal
			cross2 = False
	if cross1 or cross2:
		return who
	return None


def draw_movimiento(tablero):
	casilla_libre = make_list_of_casilla_libre_fields(tablero) # crea una lista de los cuadros vacios o libres
	cnt = len(casilla_libre)
	if cnt > 0:	# si la lista no esta vacía, elegir un lugar para 'X' y columnaocarla
		this = randrange(cnt)
		fila, columna = casilla_libre[this]
		tablero[fila][columna] = 'X'


tablero = [ [3 * j + i + 1 for i in range(3)] for j in range(3) ] # crear un tablero vacío
tablero[1][1] = 'X' # columnaocar la primer 'X' en el centro
casilla_libre = make_list_of_casilla_libre_fields(tablero)
human_turn = True # ¿De quien es turno ahora?
while len(casilla_libre):
	display_tablero(tablero)
	if human_turn:
		enter_movimiento(tablero)
		victor = victory_for(tablero,'O')
	else:	
		draw_movimiento(tablero)
		victor = victory_for(tablero,'X')
	if victor != None:
		break
	human_turn = not human_turn		
	casilla_libre = make_list_of_casilla_libre_fields(tablero)

display_tablero(tablero)
if victor == 'you':
	print("¡Has ganado!")
elif victor == 'me':
	print("¡He ganado!")
else:
	print("¡Empate!")
