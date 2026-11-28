"""FONDO DIBUJADO CON CODIGO: CORALINE LLORA EN SILENCIO Y LOS FANTASMAS SE QUEDAN CERCA.

El hueco de hueco_espejo.py visto de cerca (al doble). Coraline sentada,
abrazando las rodillas, con los ojos cerrados; le caen lagrimas. Los tres
fantasmas no dicen nada: se quedan junto a ella, como una luz muy debil que
la acompana. Se usa en cap07_r04.

Lo que se mueve: Coraline solloza (los hombros suben y bajan un pixel), le
caen lagrimas de los dos lados, y la luz de los fantasmas late como velas.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = hueco_espejo.Y_PISO
X_CORALINE = 506
OJO = (X_CORALINE + 7, Y_PISO - 48)
FANTASMAS = [("pequeno", 466, 222), ("cofia", 556, 196), ("capa", 586, 188)]
ACERCAMIENTO = (280, 135)

CAPAS = {}


def crear_capas() -> None:

    lienzo = pygame.Surface((ANCHO, ALTO))
    hueco_espejo.dibujar_hueco(lienzo, 0.45)
    CAPAS["fijo"] = lienzo

    coraline = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    partes_ramas.coraline_sentada(coraline, X_CORALINE, Y_PISO, True)
    CAPAS["coraline"] = coraline


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        crear_capas()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    # LA LUZ DEBIL DE LOS FANTASMAS, QUE LATE COMO VELAS (SE DIBUJA ANTES QUE ELLA: LA ALUMBRA POR DETRAS)
    for i in range(len(FANTASMAS)):
        quien, x, y = FANTASMAS[i]
        fuerza = 20 + int((math.sin(tiempo * 1.6 + i * 2) + 1) * 12)
        detalles_ramas.luz(lienzo, (x - 10, Y_PISO - 30), 44, (190, 206, 246), fuerza)

    # SOLLOZA: CADA TANTO LOS HOMBROS SUBEN UN PIXEL
    solloza = 1 if math.sin(tiempo * 5) > 0.6 and tiempo % 3 < 1.8 else 0
    lienzo.blit(CAPAS["coraline"], (0, -solloza))

    for i in range(len(FANTASMAS)):
        quien, x, y = FANTASMAS[i]
        alfa = 80 + int((math.sin(tiempo * 1.6 + i * 2) + 1) * 30)
        hueco_espejo.dibujar_fantasma(lienzo, quien, x, y, tiempo, alfa)

    partes_ramas.lagrimas(lienzo, OJO[0], OJO[1] - solloza, tiempo)
    partes_ramas.lagrimas(lienzo, OJO[0] - 3, OJO[1] - solloza, tiempo, 0.8)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
