"""PARTES DEL TEATRO ABANDONADO PARA LAS RAMAS DEL CAPITULO 8.

Las ramas del teatro (cap08_r14 a r18) pasan en el teatro de
teatro_abandonado.py. Aqui esta lo que se repite:

- crear_base(): el teatro frio con telaranas, los perros quietos y la luz
  palida del escenario (sin Coraline ni criatura).
- dibujar_linterna() y cono_de_luz(): la linterna de Coraline y su haz.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno
from interfaz.fondos.pintura import brillo
from interfaz.fondos import teatro_abandonado
from interfaz.fondos import partes_ramas

X_CRIATURA = teatro_abandonado.X_CRIATURA
Y_ESCENARIO = teatro_abandonado.Y_ESCENARIO
COLOR_PALIDO = teatro_abandonado.COLOR_PALIDO
COLOR_PALIDO_SOMBRA = teatro_abandonado.COLOR_PALIDO_SOMBRA


def crear_base(con_orillas: bool = True) -> pygame.Surface:

    lienzo = teatro_abandonado.crear_base()
    teatro_abandonado.dibujar_perros_quietos(lienzo)
    brillo(lienzo, (X_CRIATURA, 180), 90, (190, 196, 220), 30)

    if con_orillas:
        partes_ramas.orillas(lienzo)

    return lienzo


def dibujar_linterna(lienzo: pygame.Surface, x: int, y: int, angulo: float, prendida: bool) -> None:

    """UNA LINTERNA ROJA CON EL VIDRIO HACIA angulo (EN RADIANES). (x, y) ES SU CENTRO."""

    largo = 12
    dx, dy = math.cos(angulo), math.sin(angulo)
    atras = (x - int(dx * largo / 2), y - int(dy * largo / 2))
    frente = (x + int(dx * largo / 2), y + int(dy * largo / 2))

    capa = capa_vacia()
    pygame.draw.line(capa, (180, 40, 50), atras, frente, 4)
    pygame.draw.circle(capa, (60, 60, 70), frente, 3)
    pegar_con_contorno(lienzo, capa)

    vidrio = (255, 246, 200) if prendida else (110, 110, 120)
    pygame.draw.circle(lienzo, vidrio, frente, 2)


def cono_de_luz(lienzo: pygame.Surface, origen: tuple, angulo: float, largo: int, abre: float, fuerza: int) -> None:

    """EL HAZ DE LA LINTERNA: UN TRIANGULO DE LUZ CALIDA QUE SE ABRE, CON UN CIRCULO AL FINAL."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)

    for paso in range(5):
        k = 1 - paso / 6
        a1 = angulo - abre * k
        a2 = angulo + abre * k
        punta1 = (origen[0] + int(math.cos(a1) * largo), origen[1] + int(math.sin(a1) * largo))
        punta2 = (origen[0] + int(math.cos(a2) * largo), origen[1] + int(math.sin(a2) * largo))
        pygame.draw.polygon(capa, (255, 240, 190, fuerza // 5), [origen, punta1, punta2])

    fin = (origen[0] + int(math.cos(angulo) * largo), origen[1] + int(math.sin(angulo) * largo))
    radio = int(largo * math.tan(abre))
    pygame.draw.circle(capa, (255, 244, 210, fuerza // 3), fin, radio)

    lienzo.blit(capa, (0, 0))
