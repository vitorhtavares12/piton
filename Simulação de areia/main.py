import pygame as pg
import random

tamanho = (500, 500)
rodando = True
tam = 100
tamcelula = tamanho[1] // tam
material = "areia"

PEDRA = (4, 5)
AGUA = 3
AREIA = (1, 2)  # the two sand shades
cores = {1: (170, 180, 70), 2: (60, 60, 0), AGUA: (0, 0, 200), 4: (120, 120, 120), 5: (100, 100, 100)}

matriz = []
for i in range(tam):
    matriz.append([0] * tam)


def desenho(tela):
    tela.fill((0, 0, 0))

    for l in range(tam):
        for c in range(tam):
            if matriz[l][c] != 0:

                cor = cores[matriz[l][c]]
                pg.draw.rect(tela, cor, (c * tamcelula, l * tamcelula, tamcelula, tamcelula))
    
def mover(l, c, nova_l, nova_c):
    matriz[nova_l][nova_c], matriz[l][c] = matriz[l][c], matriz[nova_l][nova_c]

def livre(l, c, pode=(0,)):
    return 0 <= c < tam and matriz[l][c] in pode

def gravidade():
    # gravity and sliding
    for l in range(tam - 2, -1, -1):
        for c in range(tam):
            if matriz[l][c] in AREIA:
                d = random.choice((-1, 1))  # which side to try first

                if livre(l + 1, c, (0, AGUA)):
                    mover(l, c, l + 1, c)
                elif livre(l + 1, c + d, (0, AGUA)):
                    mover(l, c, l + 1, c + d)
                elif livre(l + 1, c - d, (0, AGUA)):
                    mover(l, c, l + 1, c - d)

            elif matriz[l][c] == AGUA:
                d = random.choice((-1, 1))

                if livre(l + 1, c):
                    mover(l, c, l + 1, c)
                elif livre(l + 1, c + d):
                    mover(l, c, l + 1, c + d)
                elif livre(l + 1, c - d):
                    mover(l, c, l + 1, c - d)
                elif livre(l, c + d):
                    mover(l, c, l, c + d)
            

def clique(pos):
    x, y = pos
    c = x // tamcelula   # column
    l = y // tamcelula   # row

    if 0 <= l < tam and 0 <= c < tam:
        if material == "areia":
            matriz[l][c] = random.choices(AREIA, weights=(7, 1))[0]
        if material == "agua":
            matriz[l][c] = 3
        if material == "pedra":
            matriz[l][c] = random.choices(PEDRA, weights=(2, 1))[0]

def start():
    global tela, pausado,material
    pg.init()
    tela = pg.display.set_mode(tamanho)
    pg.display.set_caption("Simulação de Areia")
    relogio = pg.time.Clock()
    rodando = True
    pausado = False

    while rodando == True:
        
        tela.fill((0, 0, 0))

        events = pg.event.get()
        for event in events:
            if event.type == pg.QUIT:
                rodando = False

            elif event.type == pg.KEYDOWN and event.key == pg.K_SPACE:
                pausado = not pausado
                pg.display.set_caption("Simulação de Areia - PAUSADO" if pausado else "Simulação de Areia")
            elif event.type == pg.KEYDOWN and event.key == pg.K_1:
                material = "areia"
            elif event.type == pg.KEYDOWN and event.key == pg.K_2:
                material = "agua"
            elif event.type == pg.KEYDOWN and event.key == pg.K_3:
                material = "pedra"
                
                
        if pg.mouse.get_pressed()[0]:
            x1, y1 = pg.mouse.get_pos()
            x0, y0 = anterior or (x1, y1)
            passos = max(abs(x1 - x0), abs(y1 - y0)) // tamcelula + 1

            for i in range(passos + 1):
                x = x0 + (x1 - x0) * i // passos
                y = y0 + (y1 - y0) * i // passos
                clique((x, y))

            anterior = (x1, y1)
        else:
            anterior = None  # button released, start a new line next time


        if not pausado:
            gravidade()

        desenho(tela)


        pg.display.flip()
    
        relogio.tick(60)
            
if __name__ == "__main__":
    start()