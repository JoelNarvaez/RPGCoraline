"""FONDO DIBUJADO CON CODIGO: "SI NO QUIERES VERLO, ME LO COMO".

La escalera del otro mundo (escalera_otra.py). Coraline, con los ojos
cerrados, pregunta quien es. Desde lo oscuro, una voz que conoce bien
contesta un poco ofendida: "ME LO COMO". Algo pequeño cae rebotando por los
escalones hasta quedar junto a ella: una canica que brilla. Se usa en
cap10_r12.

Lo que se mueve (ciclo de 6 s): el globo de la voz, la canica que rebota de
escalon en escalon con un "tic" en cada golpe, los ojos del gato y el polvo.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import escalera_otra
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

X_CORALINE = escalera_otra.X_CORALINE
Y_DESCANSO = escalera_otra.Y_DESCANSO
OJOS_GATO = escalera_otra.OJOS_GATO
QUEDA = (X_CORALINE + 30, Y_DESCANSO - 3)          # donde se queda la canica, junto a Coraline

CAPAS = {}


def posicion_canica(fase: float) -> tuple:

    """LA CANICA BAJA BRINCANDO DESDE DONDE ESTA EL GATO HASTA QUEDAR JUNTO A CORALINE."""

    avance = min(1.0, max(0.0, (fase - 2.5) / 1.5))
    x = OJOS_GATO[0] - 10 + (QUEDA[0] - OJOS_GATO[0] + 10) * avance
    brinco = abs(math.sin(avance * math.pi * 3)) * 14 * (1 - avance)
    y = OJOS_GATO[1] + 10 + (QUEDA[1] - OJOS_GATO[1] - 10) * avance - brinco

    return (int(x), int(y))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = escalera_otra.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 6

    lienzo = CAPAS["fijo"].copy()
    escalera_otra.dibujar_polvo(lienzo, tiempo)

    for dx in (-5, 5):
        pygame.draw.rect(lienzo, (120, 190, 240), (OJOS_GATO[0] + dx - 2, OJOS_GATO[1] - 1, 4, 2))

    if 0.5 < fase < 3:
        partes_ramas.globo_con_letras(lienzo, (OJOS_GATO[0] - 50, OJOS_GATO[1] - 40), "ME LO COMO",
                                      (OJOS_GATO[0] - 6, OJOS_GATO[1] - 6), False, escala=2)

    if fase > 2.5:
        canica = posicion_canica(fase)
        detalles_ramas.luz(lienzo, canica, 16, (190, 240, 210), 40)
        pygame.draw.circle(lienzo, (20, 20, 26), canica, 4)
        pygame.draw.circle(lienzo, (170, 230, 190), canica, 3)
        lienzo.set_at((canica[0] - 1, canica[1] - 1), (255, 255, 255))

        # "TIC" EN CADA REBOTE (CUANDO TOCA UN ESCALON)
        avance = min(1.0, max(0.0, (fase - 2.5) / 1.5))
        if avance < 1 and abs(math.sin(avance * math.pi * 3)) < 0.15:
            detalles_ramas.letras(lienzo, "TIC", canica[0] - 6, canica[1] - 14, (240, 240, 220))

    mostrar(ventana, lienzo)
