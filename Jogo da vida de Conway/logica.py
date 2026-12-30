import time
import os


linha = []
matriz = []

tam = 40


for i in range(tam):
        linha = []
        for o in range(tam):
            linha.append(0)
        matriz.append(linha)

def c1s(l, c):

    posx = l
    posy = c

    numero = 0

    if matriz[posx-1][posy-1] == 1: numero += 1
    if matriz[posx-1][posy] == 1: numero += 1
    if matriz[posx-1][(posy+1) % tam] == 1: numero += 1

    if matriz[posx][posy-1] == 1: numero += 1
    if matriz[posx][(posy+1) % tam] == 1: numero += 1

    if matriz[(posx+1) % tam][posy-1] == 1: numero += 1
    if matriz[(posx+1) % tam][posy] == 1: numero += 1
    if matriz[(posx+1) % tam][(posy+1) % tam] == 1: numero += 1

    return numero

matriz[0][1] = 1
matriz[1][2] = 1
matriz[2][0] = 1
matriz[2][1] = 1
matriz[2][2] = 1 #

def proxima_geracao():
    nova = [[0] * tam for _ in range(tam)]

    for l in range(tam):
        for c in range(tam):
            vizinhos = c1s(l, c)
            if matriz[l][c] == 1 and vizinhos in (2, 3):
                nova[l][c] = 1
            elif matriz[l][c] == 0 and vizinhos == 3:
                nova[l][c] = 1

    matriz[:] = nova


