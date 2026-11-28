"""PARTES DE LA TIENDA DE ROPA PARA LAS RAMAS DEL CAPITULO 3.

Las ramas de los guantes (cap03_r01, r08 y r09) pasan en la tienda de
tienda_ropa.py. crear_tienda() arma la tienda con la mama en el lugar que se
pida (cargando las camisas grises), el exhibidor de los guantes y Coraline.
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo
from interfaz.fondos import personajes
from interfaz.fondos import tienda_ropa
from interfaz.fondos import sala_actrices
from interfaz.fondos import partes_ramas

Y_PISO = tienda_ropa.Y_PISO
X_CORALINE = tienda_ropa.X_CORALINE
GUANTES = tienda_ropa.GUANTES
CAJA = pygame.Rect(570, 240, 70, Y_PISO - 240)        # el mostrador de la caja, a la derecha


def boca_mama(x: int) -> tuple:

    return (x - 6, Y_PISO - 128)


def crear_tienda(x_mama: int, mama_mira_derecha: bool = False, con_caja: bool = False) -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    tienda_ropa.dibujar_tienda(lienzo)

    personajes.dibujar_mama(lienzo, x_mama, Y_PISO, mama_mira_derecha, 1)
    personajes.dibujar_camisas(lienzo, personajes.manos_mama(x_mama, Y_PISO, mama_mira_derecha, 1))

    if con_caja:
        capa = capa_vacia()
        pygame.draw.rect(capa, (150, 110, 80), CAJA)
        pygame.draw.rect(capa, (190, 150, 110), (CAJA.x, CAJA.y, CAJA.width, 5))
        pygame.draw.rect(capa, (90, 90, 100), (CAJA.x + 30, CAJA.y - 16, 26, 16))
        pygame.draw.rect(capa, (120, 220, 140), (CAJA.x + 33, CAJA.y - 13, 14, 5))
        pegar_con_contorno(lienzo, capa)

    tienda_ropa.dibujar_exhibidor(lienzo)
    sala_actrices.dibujar_coraline(lienzo, X_CORALINE)

    for x in tienda_ropa.LAMPARAS:
        brillo(lienzo, (x, 30), 90, (250, 252, 240), 30)
    partes_ramas.orillas(lienzo)

    return lienzo
