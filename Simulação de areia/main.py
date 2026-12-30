import pygame as pg

tamanho = (500, 500)
rodando = True
tam = 100
tamcelula = tamanho[1] // tam

matriz = []
for i in range(tam):
    matriz.append([0] * tam)


def desenho(tela):
    tela.fill((255, 255, 255))

    for l in range(tam):
        for c in range(tam):
            if matriz[l][c] == 1:
                pg.draw.rect(tela, (0, 0, 0), (c * tamcelula, l * tamcelula, tamcelula, tamcelula))

    for i in range(tam):
        pos = i * tamcelula
        pg.draw.line(tela, (180, 180, 180), (pos, 0), (pos, tamanho[1]))
        pg.draw.line(tela, (180, 180, 180), (0, pos), (tamanho[0], pos))

def clique(pos):
    x, y = pos
    c = x // tamcelula   # column
    l = y // tamcelula   # row

    if 0 <= l < tam and 0 <= c < tam:
        matriz[l][c] = 1


def start():
    global tela
    pg.init()
    tela = pg.display.set_mode(tamanho)
    pg.display.set_caption("Simulação de Areia")
    relogio = pg.time.Clock()
    rodando = True

    while rodando == True:
        
        tela.fill((0, 0, 0))

        events = pg.event.get()
        for event in events:
            if event.type == pg.QUIT:
                rodando = False
            elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                            clique(event.pos)
            elif event.type == pg.KEYDOWN and event.key == pg.K_SPACE:
                pausado = not pausado
                pg.display.set_caption("Simulação de Areia - PAUSADO" if pausado else "Simulação de Areia")


        desenho(tela)
        pg.display.flip()
    
        relogio.tick(60)
            
if __name__ == "__main__":
    start()