"""FONDO DIBUJADO CON CODIGO: EN LA ESCUELA, NADIE LE CREE LO DEL CIRCO... Y NO LE IMPORTA.

Un lugar nuevo: el patio de la escuela en la manana. Atras, el edificio de
ladrillo con ventanas, la puerta con su letrero "ESCUELA" y una campana;
en el piso, un avion de gis. Coraline les cuenta a tres companeras (el
mismo dibujo de Coraline chica con otro pelo y otro impermeable, de
pozo_ramas.py) que esta noche vera un circo de ratones: en su nube, un
ratoncito en una carpa de rayas. Las companeras la miran con signos de
pregunta y una se rie, pero Coraline sonrie igual: por primera vez, no le
importa. Se usa en cap13_r19.

Lo que se mueve: el ratoncito que hace malabares en la nube, los signos de
pregunta, la risita de la companera, la campana que se mece y las hojas
que vuelan.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, degradado, mezclar, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import pozo_ramas
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas

Y_PISO = 300
X_CORALINE = 452
NINAS = [("castana", 516), ("rubia", 562), ("pelirroja", 606)]
NUBE = pygame.Rect(404, 80, 100, 68)
CAMPANA = (590, 64)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    degradado(lienzo, pygame.Rect(0, 0, ANCHO, 200), (150, 196, 236), (226, 230, 230), 10)
    brillo(lienzo, (100, 40), 160, (255, 250, 220), 100)

    # EL EDIFICIO DE LADRILLO
    edificio = pygame.Rect(0, 40, ANCHO, Y_PISO - 40)
    pygame.draw.rect(lienzo, (170, 90, 70), edificio)
    for fila, y in enumerate(range(edificio.y, Y_PISO, 6)):
        pygame.draw.line(lienzo, (140, 70, 56), (0, y), (ANCHO, y))
        for x in range((fila % 2) * 8, ANCHO, 16):
            pygame.draw.line(lienzo, (140, 70, 56), (x, y), (x, y + 6))
    pygame.draw.rect(lienzo, (120, 110, 110), (0, 34, ANCHO, 8))
    for x in range(30, ANCHO, 110):
        ventana = pygame.Rect(x, 80, 54, 60)
        pygame.draw.rect(lienzo, (240, 236, 226), ventana.inflate(6, 6))
        degradado(lienzo, ventana, (170, 200, 220), (120, 150, 180), 4)
        pygame.draw.line(lienzo, (240, 236, 226), ventana.midtop, ventana.midbottom, 2)
        pygame.draw.line(lienzo, (240, 236, 226), ventana.midleft, ventana.midright, 2)

    # LA PUERTA CON SU LETRERO
    puerta = pygame.Rect(470, 180, 60, Y_PISO - 180)
    pygame.draw.rect(lienzo, (240, 236, 226), puerta.inflate(8, 6))
    pygame.draw.rect(lienzo, (60, 90, 120), puerta)
    pygame.draw.line(lienzo, (40, 60, 90), puerta.midtop, puerta.midbottom, 2)
    letrero = pygame.Rect(452, 156, 96, 18)
    pygame.draw.rect(lienzo, COLOR_CONTORNO, letrero.inflate(2, 2))
    pygame.draw.rect(lienzo, (30, 70, 60), letrero)
    detalles_ramas.letras(lienzo, "ESCUELA", letrero.x + 21, letrero.y + 4, (240, 240, 230), 2)

    # EL PATIO Y EL AVION DE GIS
    degradado(lienzo, pygame.Rect(0, Y_PISO, ANCHO, ALTO - Y_PISO), (150, 150, 156), (110, 110, 118), 4)
    gis = (240, 240, 236)
    for k, (dx, dy) in enumerate([(0, 0), (0, 1), (-1, 2), (1, 2), (0, 3)]):
        pygame.draw.rect(lienzo, gis, (330 + dx * 22 + k * 0, Y_PISO + 8 + dy * 12, 22, 12), 1)
    pygame.draw.rect(lienzo, mezclar((150, 150, 156), (0, 0, 0), 0.2), (0, Y_PISO, ANCHO, 3))

    orillas_oscuras(lienzo)
    return lienzo


def dibujar_nube(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA CARPA DE RAYAS DEL CIRCO Y UN RATONCITO HACIENDO MALABARES."""

    detalles_ramas.nube(lienzo, NUBE, (X_CORALINE + 4, Y_PISO - 94))
    x, y = NUBE.centerx, NUBE.centery + 10
    for k in range(4):
        color = (220, 60, 70) if k % 2 == 0 else (246, 240, 230)
        pygame.draw.polygon(lienzo, color, [(x, y - 26), (x - 26 + k * 13, y), (x - 13 + k * 13, y)])
    pygame.draw.line(lienzo, COLOR_CONTORNO, (x, y - 26), (x, y - 32))
    pygame.draw.polygon(lienzo, (250, 200, 80), [(x, y - 32), (x + 7, y - 30), (x, y - 28)])

    salta = int(abs(math.sin(tiempo * 4)) * 6)
    rx, ry = x + 30, y - 4 - salta
    pygame.draw.ellipse(lienzo, (130, 120, 120), (rx - 5, ry - 3, 10, 7))
    pygame.draw.circle(lienzo, (130, 120, 120), (rx + 4, ry - 4), 3)
    pygame.draw.circle(lienzo, (230, 160, 170), (rx + 3, ry - 7), 2)
    for k, color in enumerate([(240, 80, 80), (80, 160, 240), (250, 210, 80)]):
        angulo = tiempo * 5 + k * 2.1
        lienzo.set_at((rx + int(math.cos(angulo) * 6), ry - 12 + int(math.sin(angulo) * 4)), color)
        lienzo.set_at((rx + int(math.cos(angulo) * 6) + 1, ry - 12 + int(math.sin(angulo) * 4)), color)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        lienzo = crear_fijo()
        personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 16, True)
        for quien, x in NINAS:
            sprite = pozo_ramas.nina(quien, False)
            detalles_ramas.dibujar_sprite(lienzo, personajes.con_contorno(sprite), x, Y_PISO + 18)
        CAPAS["fijo"] = lienzo

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    # LA CAMPANA QUE SE MECE
    mece = math.sin(tiempo * 2) * 0.3
    pygame.draw.line(lienzo, (80, 70, 60), (CAMPANA[0] - 14, CAMPANA[1] - 16), (CAMPANA[0] + 14, CAMPANA[1] - 16), 3)
    punta = (CAMPANA[0] + int(math.sin(mece) * 10), CAMPANA[1] + 4)
    pygame.draw.polygon(lienzo, (200, 170, 80), [(CAMPANA[0], CAMPANA[1] - 16), (punta[0] - 8, punta[1]), (punta[0] + 8, punta[1])])
    pygame.draw.polygon(lienzo, COLOR_CONTORNO, [(CAMPANA[0], CAMPANA[1] - 16), (punta[0] - 8, punta[1]), (punta[0] + 8, punta[1])], 1)

    for i, (quien, x) in enumerate(NINAS):
        salto = int(abs(math.sin(tiempo * 2.5 + i)) * 3)
        if i != 1:
            detalles_ramas.letras(lienzo, "?", x - 2, Y_PISO - 92 - salto, (250, 246, 230), 3)
    casa_ramas.golpe_risa(lienzo, NINAS[1][1] - 6, Y_PISO - 86, tiempo, 0.2, (250, 246, 230))

    dibujar_nube(lienzo, tiempo)
    detalles_ramas.corazon(lienzo, X_CORALINE - 22, Y_PISO - 70 + int(math.sin(tiempo * 2) * 2), (236, 110, 130))

    for k in range(6):
        avance = (tiempo * 0.1 + k / 6) % 1
        x = int(ANCHO - avance * 300)
        y = int(30 + k * 30 + math.sin(tiempo * 2 + k) * 10)
        pygame.draw.ellipse(lienzo, (220, 150, 60) if k % 2 else (190, 110, 50), (x, y, 4, 3))

    mostrar(ventana, lienzo)
