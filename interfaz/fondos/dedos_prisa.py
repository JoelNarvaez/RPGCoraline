"""FONDO DIBUJADO CON CODIGO: LOS DEDOS LARGOS SE MUEVEN SOLOS, COMO CON PRISA.

La cocina del desayuno (cocina_ramas.py) vista de cerca (al doble): la otra
madre repite el juramento con la mano derecha en alto, despacio y sin dejar
de sonreir. Sobre su mano se dibujan sus dedos largos y palidos, que se
mueven solos, cada uno a su ritmo, como si tuvieran prisa por algo. Se usa
en cap08_r11.

Lo que se mueve: los cinco dedos (cada uno se dobla y se estira por su
cuenta), rayitas de movimiento cuando se agitan, los botones y el vapor.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import cocina_ramas

MANO = (cocina_ramas.X_MADRE - 25, 166)
ACERCAMIENTO = (390, 82)

COLOR_DEDO = (236, 226, 214)
COLOR_DEDO_SOMBRA = (190, 176, 170)
COLOR_UNA = (200, 30, 40)

CAPAS = {}


def dibujar_dedos(lienzo: pygame.Surface, tiempo: float) -> None:

    """CINCO DEDOS LARGOS DESDE LA PALMA; CADA UNO SE DOBLA CON SU PROPIO RITMO."""

    x, y = MANO
    pygame.draw.ellipse(lienzo, COLOR_DEDO, (x - 5, y - 2, 10, 8))

    agitados = 0

    for i in range(5):

        base = (x - 4 + i * 2, y - 1) if i < 4 else (x + 4, y + 3)
        ritmo = math.sin(tiempo * (5 + i * 1.7) + i * 2)
        if abs(ritmo) > 0.8:
            agitados = agitados + 1

        # EL DEDO TIENE DOS PARTES: SE DOBLA EN EL NUDILLO SEGUN EL RITMO
        angulo = -1.75 + (i - 2) * 0.18 + ritmo * 0.35
        largo = 7 if i < 4 else 5
        nudillo = (base[0] + int(math.cos(angulo) * largo), base[1] + int(math.sin(angulo) * largo))
        angulo2 = angulo + ritmo * 0.6
        punta = (nudillo[0] + int(math.cos(angulo2) * 5), nudillo[1] + int(math.sin(angulo2) * 5))

        pygame.draw.line(lienzo, COLOR_DEDO_SOMBRA, (base[0] + 1, base[1]), (nudillo[0] + 1, nudillo[1]))
        pygame.draw.line(lienzo, COLOR_DEDO, base, nudillo)
        pygame.draw.line(lienzo, COLOR_DEDO, nudillo, punta)
        lienzo.set_at(punta, COLOR_UNA)

    if agitados >= 2:
        detalles_ramas.lineas_movimiento(lienzo, x + 8, y - 16, 10, False, (250, 240, 230))
        detalles_ramas.lineas_movimiento(lienzo, x - 8, y - 16, 10, True, (250, 240, 230))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = cocina_ramas.crear_base("despedir", True, True, False)

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    cocina_ramas.botones(lienzo, tiempo)
    dibujar_dedos(lienzo, tiempo)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
