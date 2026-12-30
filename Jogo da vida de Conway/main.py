import pygame as pg
from logica import matriz, tam, proxima_geracao

tamanho = 500
tamcelula = tamanho // tam

def desenho(tela):
    tela.fill((255, 255, 255))

    # células vivas
    for l in range(tam):
        for c in range(tam):
            if matriz[l][c] == 1:
                pg.draw.rect(tela, (0, 0, 0), (c * tamcelula, l * tamcelula, tamcelula, tamcelula))

    # linhas da grade
    for i in range(tam):
        pos = i * tamcelula
        pg.draw.line(tela, (180, 180, 180), (pos, 0), (pos, tamanho))
        pg.draw.line(tela, (180, 180, 180), (0, pos), (tamanho, pos))

    pg.display.flip()

def clique(pos):
    x, y = pos
    c = x // tamcelula
    l = y // tamcelula

    # ignora cliques na sobra da janela, fora da grade
    if l < tam and c < tam:
        matriz[l][c] = 1 - matriz[l][c]  # viva vira morta, morta vira viva

def start():
    pg.init()
    tela = pg.display.set_mode((tamanho, tamanho))
    relogio = pg.time.Clock()
    rodando = True
    pausado = False
    intervalo = 250  # milissegundos entre gerações (250 = 4 por segundo)
    ultima = pg.time.get_ticks()
    pg.display.set_caption("Jogo da Vida")

    while rodando:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                rodando = False
            elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                clique(event.pos)
            elif event.type == pg.KEYDOWN and event.key == pg.K_SPACE:
                pausado = not pausado
                pg.display.set_caption("Jogo da Vida - PAUSADO" if pausado else "Jogo da Vida")

        agora = pg.time.get_ticks()
        if not pausado and agora - ultima >= intervalo:
            proxima_geracao()
            ultima = agora

        desenho(tela)
        matriz = []
        relogio.tick(60)  # atualizações da janela por segundo

    pg.quit()

if __name__ == "__main__":
    start()