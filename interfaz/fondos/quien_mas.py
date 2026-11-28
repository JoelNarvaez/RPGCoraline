"""FONDO DIBUJADO CON CODIGO: "SOY TU OTRA MADRE. ¿QUIEN MAS?".

La cocina del otro mundo (otra_cocina.py), con la otra madre cargando el
pollo asado. A la pregunta de Coraline contesta "¿QUIEN MAS?" como si fuera
obvio, y sus botones brillan con la luz de la vela: dos destellos grandes que
laten. Luego: "TE HICE TU COMIDA FAVORITA" (un corazoncito sobre el pollo).
Se usa en cap03_r22.

Lo que se mueve (ciclo de 6 s): los destellos de los botones, el globo, el
vapor del pollo, la flama de la vela y el corazoncito.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import otra_cocina
from interfaz.fondos import sala_actrices
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

X_MADRE = otra_cocina.X_MADRE
BOCA = (X_MADRE, 158)

CAPAS = {}


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = otra_cocina.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 6

    lienzo = CAPAS["fijo"].copy()
    pollo = personajes.charola_otra_madre(X_MADRE)
    sala_actrices.dibujar_vapor(lienzo, pollo[0], pollo[1] - 8, tiempo)
    otra_cocina.dibujar_flama(lienzo, tiempo)
    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)

    # LOS BOTONES BRILLAN CON LA VELA
    for x, y in personajes.ojos_otra_madre(X_MADRE):
        largo = 3 + int((math.sin(tiempo * 4) + 1) * 3)
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            pygame.draw.line(lienzo, (255, 230, 170), (x + dx * 3, y + dy * 3), (x + dx * (3 + largo), y + dy * (3 + largo)))

    if fase < 3.5:
        partes_ramas.globo_con_letras(lienzo, (530, 110), "¿QUIÉN MÁS?", BOCA, False, escala=2)
    else:
        sube = (fase - 3.5) / 2.5
        detalles_ramas.corazon(lienzo, pollo[0] - 7, pollo[1] - 24 - int(sube * 20), (240, 90, 120), 2)

    mostrar(ventana, lienzo)
