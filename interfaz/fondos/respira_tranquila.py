"""FONDO DIBUJADO CON CODIGO: POR FIN TRANQUILA. EL SOL SE PONE DETRAS DE LA CASA.

El claro con el pozo tapado de tablas (pozo_tablas.py), mas tarde: el sol
ya se esta escondiendo detras de la casa rosa y todo se vuelve naranja y
morado. Coraline esta sentada en el pasto junto al pozo, abrazando sus
rodillas, con los ojos cerrados: respira tranquila por primera vez en
mucho tiempo (nubecitas suaves de aliento y un corazoncito). Se usa en
cap13_r04.

Lo que se mueve: la respiracion lenta de Coraline, el corazoncito, las
luciernagas y el resplandor del sol que se va.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import pozo_tablas
from interfaz.fondos import pozo_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = pozo_tablas.Y_PISO
X_CORALINE = pozo_tablas.POZO[0] + 54

CAPAS = {}


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        lienzo = pozo_ramas.atardecer("anochecer")
        detalles_ramas.luz(lienzo, (610, 96), 120, (255, 150, 90), 120)
        partes_ramas.coraline_sentada(lienzo, X_CORALINE, Y_PISO + 16, True)
        CAPAS["fijo"] = lienzo

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    pozo_tablas.dibujar_luciernagas(lienzo, tiempo)

    # RESPIRACION LENTA: UNA NUBECITA CADA 3 SEGUNDOS
    fase = (tiempo % 3) / 3
    if fase < 0.6:
        capa = pygame.Surface((12, 7), pygame.SRCALPHA)
        pygame.draw.ellipse(capa, (240, 236, 250, int(160 * (1 - fase / 0.6))), capa.get_rect())
        lienzo.blit(capa, (X_CORALINE + 14 + int(fase * 14), Y_PISO - 38 - int(fase * 10)))

    sube = (tiempo * 0.25) % 1
    detalles_ramas.corazon(lienzo, X_CORALINE - 4, Y_PISO - 64 - int(sube * 20), (236, 120, 140))

    mostrar(ventana, lienzo)
