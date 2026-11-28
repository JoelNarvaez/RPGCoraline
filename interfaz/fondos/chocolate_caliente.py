"""FONDO DIBUJADO CON CODIGO: UN CHOCOLATE CALIENTE DE REGRESO A CASA.

Una cafeteria chiquita del centro, en una tarde lluviosa: ventana grande con
la lluvia y la calle gris, una mesita redonda con dos tazas de chocolate.
La mama se rie (todavia de lo que dijo Coraline) y Coraline, por un rato, se
olvida de la ropa gris: le salen corazoncitos. Se usa en cap03_r10.

Lo que se mueve: la lluvia de la ventana, el vapor de las dos tazas, la risa
de la mama y los corazoncitos.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, degradado, brillo, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import sala_actrices
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = 300
VENTANA = pygame.Rect(420, 50, 200, 130)
MESA = (520, 252)
X_CORALINE = 470
X_MAMA = 584
TAZAS = [(MESA[0] - 12, MESA[1] - 6), (MESA[0] + 12, MESA[1] - 6)]

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_PISO), (120, 80, 60), (170, 120, 90), 10)
    for x in range(0, ANCHO, 18):
        pygame.draw.line(lienzo, (150, 104, 78), (x, 0), (x, Y_PISO))
    pygame.draw.rect(lienzo, (90, 60, 46), (0, Y_PISO, ANCHO, ALTO - Y_PISO))
    for x in range(0, ANCHO, 24):
        pygame.draw.line(lienzo, (76, 50, 40), (x, Y_PISO), (x, ALTO))

    # LA VENTANA CON LA CALLE GRIS
    pygame.draw.rect(lienzo, (70, 50, 40), VENTANA.inflate(10, 10))
    degradado(lienzo, VENTANA, (150, 156, 166), (110, 116, 126), 6)
    for i, (x, alto) in enumerate([(430, 50), (470, 70), (520, 40), (560, 80), (600, 56)]):
        pygame.draw.rect(lienzo, (96, 100, 110), (x, VENTANA.bottom - alto, 34, alto))
    pygame.draw.line(lienzo, (70, 50, 40), (VENTANA.centerx, VENTANA.y), (VENTANA.centerx, VENTANA.bottom), 4)

    personajes.dibujar_mama(lienzo, X_MAMA, Y_PISO, False, 1)
    sala_actrices.dibujar_coraline(lienzo, X_CORALINE)

    capa = capa_vacia()
    pygame.draw.ellipse(capa, (240, 236, 226), (MESA[0] - 30, MESA[1] - 4, 60, 10))
    pygame.draw.line(capa, (80, 60, 50), (MESA[0], MESA[1] + 4), (MESA[0], Y_PISO), 3)
    pygame.draw.line(capa, (80, 60, 50), (MESA[0] - 10, Y_PISO), (MESA[0] + 10, Y_PISO), 3)
    for x, y in TAZAS:
        pygame.draw.rect(capa, (220, 90, 90), (x - 4, y - 6, 8, 7))
        pygame.draw.ellipse(capa, (110, 60, 40), (x - 4, y - 7, 8, 3))
    pegar_con_contorno(lienzo, capa)

    brillo(lienzo, (MESA[0], MESA[1] - 30), 80, (255, 210, 150), 50)
    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    for i in range(16):
        x = VENTANA.x + 4 + (i * 13) % (VENTANA.width - 8)
        y = VENTANA.y + int((tiempo * 70 + i * 17) % VENTANA.height)
        pygame.draw.line(lienzo, (200, 210, 230), (x, y), (x - 1, y + 4))

    for x, y in TAZAS:
        sala_actrices.dibujar_vapor(lienzo, x, y - 4, tiempo + x)

    brinco = int(abs(math.sin(tiempo * 6)) * 3)
    detalles_ramas.letras(lienzo, "JA JA", X_MAMA - 10, Y_PISO - 168 - brinco, (240, 140, 170), 2)

    fase = (tiempo * 0.4) % 1
    detalles_ramas.corazon(lienzo, X_CORALINE - 4, Y_PISO - 100 - int(fase * 24), (240, 120, 150))

    mostrar(ventana, lienzo)
