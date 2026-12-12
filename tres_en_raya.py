tablero = ["-"]*9
combinaciones = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
def mostrar_tablero():    
    print(f"{tablero[0]} | {tablero[1]} | {tablero[2]}")
    print(f"{tablero[3]} | {tablero[4]} | {tablero[5]}")
    print(f"{tablero[6]} | {tablero[7]} | {tablero[8]}")
mostrar_tablero()
ganador = False
for turno in range(9):
    casilla = int(input('introduce la casilla: '))
    while casilla < 0 or casilla > 8 or tablero[casilla] != '-':
        print('casilla no valida ,elige otra')
        casilla = int(input('introduce la casilla: '))
    if turno % 2 == 0:
        tablero[casilla] = 'x'
    else:
        tablero[casilla] = 'o'
    mostrar_tablero()
    for a, b, c in combinaciones:
        
        if tablero[a] == tablero[b] == tablero[c] and tablero[a]  != '-':
            print('Enhorabuena, has ganado')
            ganador = True
            break 
    if ganador :
        break
if ganador == False:
    print('Empate')
        

    


