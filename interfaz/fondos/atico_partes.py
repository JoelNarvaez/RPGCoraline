"""PARTES DEL ATICO DEL ANCIANO PARA LAS RAMAS DE LOS CAPITULOS 1 Y 2.

Las ramas del anciano de los ratones (cap01_r03 y cap02_r02, r12 a r15)
pasan en el atico de atico_ratones.py. dibujar_base() pega el cuarto fijo
con el foco y los ojos del anciano; cada rama le pone encima lo suyo.
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos import atico_ratones
from interfaz.fondos import partes_ramas

Y_PISO = atico_ratones.Y_PISO
X_CORALINE = atico_ratones.X_CORALINE
CAJA = atico_ratones.CAJA
HOMBRO = atico_ratones.HOMBRO_ANCIANO
BOCA_ANCIANO = (536, 102)
CABEZA_CORALINE = (X_CORALINE + 4, Y_PISO - 92)

CAPAS = {}


def dibujar_base(lienzo: pygame.Surface, tiempo: float) -> None:

    if "fijo" not in CAPAS:
        fijo = atico_ratones.crear_fijo()
        partes_ramas.orillas(fijo)
        CAPAS["fijo"] = fijo

    lienzo.blit(CAPAS["fijo"], (0, 0))
    atico_ratones.dibujar_foco(lienzo, tiempo)
    atico_ratones.dibujar_ojos_anciano(lienzo, tiempo)


def nuevo_lienzo() -> pygame.Surface:

    return pygame.Surface((ANCHO, ALTO))
