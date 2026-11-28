"""FONDO DIBUJADO CON CODIGO: "¿POR QUE ME DIJERON POBRECITA?".

La sala de la tele con la mama y su cafe (tele_ramas.py). Coraline dice que
las vecinas estan bien, pero no deja de pensar en lo que oyo: en su nube
aparece la palabra "POBRECITA", y a su alrededor dan vueltas signos de
pregunta. La mama toma su cafe sin darse cuenta. Se usa en cap02_r17.

Lo que se mueve: los signos de pregunta que giran, la palabra que tiembla,
el vapor del cafe.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import detalles_ramas
from interfaz.fondos import tele_ramas

NUBE = pygame.Rect(410, 92, 84, 44)

CAPAS = {}


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = tele_ramas.crear_sala(True)

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    tele_ramas.vapor(lienzo, tiempo)

    detalles_ramas.nube(lienzo, NUBE, tele_ramas.CABEZA_CORALINE)
    temblor = int(math.sin(tiempo * 14))
    detalles_ramas.letras(lienzo, "POBRECITA", NUBE.centerx - 17 + temblor, NUBE.centery - 3, (110, 70, 110))

    for i in range(3):
        angulo = tiempo * 1.4 + i * 2.1
        x = NUBE.centerx + int(math.cos(angulo) * 34) - 2
        y = NUBE.centery + int(math.sin(angulo) * 18) - 3
        detalles_ramas.letras(lienzo, "?", x, y, (200, 120, 150))

    mostrar(ventana, lienzo)
