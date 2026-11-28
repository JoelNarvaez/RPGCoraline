"""PARTES DEL SALON DE LA PUERTA PEQUENA PARA LAS RAMAS DEL CAPITULO 3.

Las ramas de cap03_r03, r15, r17 y r18 pasan en el salon de salon_puerta.py,
cuando Coraline ya tiene la llave y esta sola en casa. crear_salon() arma el
salon (con la llave fuera de su clavo) y, si se pide, la penumbra de la
tarde.
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos import salon_puerta
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = salon_puerta.Y_PISO
PUERTA = salon_puerta.PUERTA


def crear_salon(penumbra: int = 0, con_orillas: bool = True) -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    salon_puerta.dibujar_pared(lienzo)
    salon_puerta.dibujar_piso(lienzo)
    salon_puerta.dibujar_cocina(lienzo, False)
    salon_puerta.dibujar_puerta(lienzo)
    salon_puerta.dibujar_luces(lienzo)

    if penumbra:
        detalles_ramas.oscurecer(lienzo, (16, 20, 44, penumbra))

    if con_orillas:
        partes_ramas.orillas(lienzo)

    return lienzo


def dibujar_llave(lienzo: pygame.Surface, x: int, y: int) -> None:

    """LA LLAVE NEGRA EN LA MANO DE CORALINE."""

    pygame.draw.circle(lienzo, (30, 26, 34), (x, y), 3, 1)
    pygame.draw.line(lienzo, (30, 26, 34), (x + 3, y), (x + 12, y))
    pygame.draw.line(lienzo, (30, 26, 34), (x + 10, y), (x + 10, y + 3))
    pygame.draw.line(lienzo, (30, 26, 34), (x + 7, y), (x + 7, y + 2))
