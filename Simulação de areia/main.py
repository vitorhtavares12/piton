import pygame as pg
import random

tamanho = (500, 500)
rodando = True
tam = 100
tamcelula = tamanho[1] // tam

matriz = []
for i in range(tam):
    matriz.append([0] * tam)


def desenho(tela):
    tela.fill((0, 0, 0))

    for l in range(tam):
        for c in range(tam):
            if matriz[l][c] == 1:
                corzinha = (150, 130, 90)
                
                pg.draw.rect(tela, corzinha, (c * tamcelula, l * tamcelula, tamcelula, tamcelula))
                
    

def gravidade():
    #gravidade e deslize
    for l in range(tam - 2, -1, -1):
        for c in range(tam):
            if matriz[l][c] == 0:
                continue

            lados = [-1, 1]
            random.shuffle(lados)

            #areia
            if matriz[l + 1][c] == 0:  # straight down
                matriz[l][c] = 0
                matriz[l + 1][c] = 1
                continue
            
            for d in lados:
                nova_c = c + d
                if 0 <= nova_c < tam and matriz[l + 1][nova_c] == 0:
                    matriz[l][c] = 0
                    matriz[l + 1][nova_c] = 1
                    break  # already moved, stop trying

            #agua
            if matriz[l + 1][c] == 0:  # straight down
                matriz[l][c] = 0
                matriz[l + 1][c] = 1
                continue
                        
            for d in lados:
                nova_c = c + d
                if 0 <= nova_c < tam and matriz[l + 1][nova_c] == 0:
                    matriz[l][c] = 0
                    matriz[l + 1][nova_c] = 1
                    break  # already moved, stop trying





def clique(pos):
    x, y = pos
    c = x // tamcelula   # column
    l = y // tamcelula   # row

    if 0 <= l < tam and 0 <= c < tam:
        matriz[l][c] = 1


def start():
    global tela, pausado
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
            elif pg.mouse.get_pressed()[0]:  # [0] = left button
                clique(pg.mouse.get_pos())
            elif event.type == pg.KEYDOWN and event.key == pg.K_SPACE:
                pausado = not pausado
                pg.display.set_caption("Simulação de Areia - PAUSADO" if pausado else "Simulação de Areia")

        if not pausado:
            gravidade()

        desenho(tela)


        pg.display.flip()
    
        relogio.tick(60)
            
if __name__ == "__main__":
    start()