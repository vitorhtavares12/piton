import pygame as pg
import pygame_widgets
from pygame_widgets.slider import Slider
from pygame_widgets.textbox import TextBox
import math

tamanho = 1200, 700 #l, a
posicao_canhao = (300, 430)

class Planeta():
    def __init__(self, cor, x, y, r, xvel, yvel, massa):
        self.tempo_inicio = pg.time.get_ticks()
        self.cor = cor
        self.x = x
        self.y = y
        self.r = r
        self.xvel = xvel
        self.yvel = yvel
        self.massa = massa

    def desenhar(self):
        pg.draw.circle(tela, self.cor, (self.x, self.y), self.r)
    
    def mover(self):
        def colisao(c1, c2):
                distancia = math.sqrt((c2.x-c1.x)**2 + (c2.y-c1.y)**2)
        
                if distancia <= c1.r + c2.r:
                    return True
                return 
        
        if not colisao(terra, bola):
            self.x = self.x + self.xvel
            self.y = self.y + self.yvel

        
    def gravidade(self, terra):
        dx = terra.x - self.x
        dy = terra.y - self.y
        distancia = ((dx**2) + (dy**2)) ** 0.5

        a = 20 * terra.massa / distancia**2
        ax = a * dx / distancia 
        ay = a * dy / distancia

        self.xvel = self.xvel + ax
        self.yvel = self.yvel + ay
    def mirar(self):
        global dx, dy
        mouse_x, mouse_y = pg.mouse.get_pos()

        dx = mouse_x - self.x
        dy = mouse_y - self.y

        distancia = math.sqrt(dx**2 + dy**2)

        if distancia != 0:
            velocidade = slider.getValue()
            print(slider.getValue())
            self.xvel = dx / distancia * velocidade
            self.yvel = dy / distancia * velocidade

def canhao():
    mouse_x, mouse_y = pg.mouse.get_pos()
    dx = mouse_x - posicao_canhao[0]
    dy = mouse_y - posicao_canhao[1]
    angulo = math.degrees(math.atan2(dy, dx))

    canhao = pg.Surface((100, 30), pg.SRCALPHA)
    canhao.fill((255, 0, 0))

    rotacionado = pg.transform.rotate(canhao, -angulo)
    rect = rotacionado.get_rect(center=posicao_canhao)

    tela.blit(rotacionado, rect)

class Cursor():
    def desenhar(self):
        x, y = pg.mouse.get_pos()
        pg.draw.circle(tela, (0,200,0), (x, y), 10)

rodando = True

pg.init()
tela = pg.display.set_mode(tamanho)
slider = Slider(tela, 100, 20, 100, 40, min=0, max=5, step=0.1, initial=2)
output = TextBox(tela, 225, 15, 80, 50, fontSize=30)
output.disable()

terra = Planeta((0, 0, 200), tamanho[0]/2, tamanho[1]/2, 250, 0, 0, 59)

relogio = pg.time.Clock()

bolas = []
        
while rodando == True:
    
    tela.fill((0, 0, 0))

    events = pg.event.get()
    for event in events:
        if event.type == pg.QUIT:
            rodando = False

        if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            nova_bola = Planeta((200, 0, 0), 300, 450, 10, 0, 0, 50)
            nova_bola.mirar()
            bolas.append(nova_bola)
    
    terra.desenhar()  
        
    for bola in bolas:
        bola.desenhar()
        bola.mover()
        bola.gravidade(terra)

    output.setText(slider.getValue())
    pygame_widgets.update(events)

    cursor = Cursor()
    cursor.desenhar()

    canhao()
    canhao_base = pg.draw.rect(tela, (100, 100, 100), (300, 400, 80, 50))

    pg.display.flip()
    relogio.tick(60)
    
    pg.display.flip()