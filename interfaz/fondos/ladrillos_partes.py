"""PARTES DEL SALON CON LA PUERTA ABIERTA A LOS LADRILLOS (RAMAS DEL CAPITULO 1)."""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, brillo
from interfaz.fondos import personajes
from interfaz.fondos import salon_puerta
from interfaz.fondos import salon_ladrillos
from interfaz.fondos import partes_ramas

Y_PISO = salon_puerta.Y_PISO
PUERTA = salon_puerta.PUERTA
LLAVE = salon_puerta.LLAVE
X_MAMA = 572
X_CORALINE = 430
BOCA_MAMA = (X_MAMA - 8, Y_PISO + 4 - 124)


def crear_salon(x_mama: int = X_MAMA, x_coraline: int = X_CORALINE, con_orillas: bool = True) -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    salon_puerta.dibujar_pared(lienzo)
    salon_puerta.dibujar_piso(lienzo)
    salon_puerta.dibujar_cocina(lienzo, False)
    salon_ladrillos.dibujar_ladrillos(lienzo)
    salon_ladrillos.dibujar_hoja_abierta(lienzo)

    if x_mama:
        personajes.dibujar_mama(lienzo, x_mama, Y_PISO + 4, False, 1)
    if x_coraline:
        personajes.dibujar_coraline_chica(lienzo, x_coraline, Y_PISO + 4, True)

    brillo(lienzo, (salon_puerta.COCINA.x - 10, salon_puerta.COCINA.centery + 40), 130, (255, 196, 120), 80)
    brillo(lienzo, PUERTA.center, 80, (150, 225, 225), 60)

    if con_orillas:
        partes_ramas.orillas(lienzo)

    return lienzo
