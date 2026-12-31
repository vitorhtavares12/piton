import pygame as pg
from logica import result, n as tam, proxima_geracao, matriz
import logica
tamanho = 500
tamcelula = tamanho // tam
cinza = (20, 20, 20)

def desenho(tela):
    tela.fill((0, 0, 0))

    for l, linha in enumerate(matriz[-tam:]):
        for c in range(tam):
            if linha[c] == 1:
                pg.draw.rect(tela, (255, 255, 255), (c * tamcelula, l * tamcelula, tamcelula, tamcelula))

    # linhas da grade
    for i in range(tam):
        pos = i * tamcelula

        
        pg.draw.line(tela, cinza, (pos, 0), (pos, tamanho))
        pg.draw.line(tela, cinza, (0, pos), (tamanho, pos))

    pg.display.flip()

def start():

    global matriz
    pg.init()
    tela = pg.display.set_mode((tamanho, tamanho))
    relogio = pg.time.Clock()
    rodando = True
    intervalo = 50  # milissegundos entre gerações (250 = 4 por segundo)
    ultima = pg.time.get_ticks()
    escolhido = False
    pg.display.set_caption("Automato Celular 1D")

    botoes = [pg.Rect(50 + i * 70, 80, 50, 25) for i in range(5)]

    while rodando:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                rodando = False
            elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1 and not escolhido:
                for numero, botao in enumerate(botoes, start=1):
                    if botao.collidepoint(event.pos):
                        logica.rule = numero
                        escolhido = True

        if escolhido == True:

            agora = pg.time.get_ticks()
            if agora - ultima >= intervalo:
                proxima_geracao()
                ultima = agora

            
            desenho(tela)

        else:
            tela.fill((0, 0, 0))

            fonte = pg.font.SysFont("arial", 15)

            for i, botao in enumerate(botoes, start=1):
                pg.draw.rect(tela, (100, 100, 100), botao)

                texto = fonte.render(f"Regra {i}", True, (250, 250, 250))
                tela.blit(texto, (botao.x+5, botao.y+5))

            pg.display.flip()

        relogio.tick(60)  # atualizações da janela por segundo
    pg.quit()

if __name__ == "__main__":
    start()