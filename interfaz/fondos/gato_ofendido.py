"""FONDO DIBUJADO CON CODIGO: EL GATO OFENDIDO LA SIGUE CON LA COLA MUY PARADA.

El descanso de la escalera (gato_canica.py). Coraline tomo la canica (brilla
en su mano) y dejo al gato en el piso. El gato la sigue de todos modos y suelta
un resoplido de ofendido. Coraline le da las gracias otra vez ("¡GRACIAS!") y
el gato hace como que no oye. Se usa en cap10_r04.

Lo que se mueve: el resoplido del gato (nubecita que sale cada 3 s), la canica que late en la mano de Coraline y
el globo que aparece y se va.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import escalera_otra
from interfaz.fondos import gato_canica
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = gato_canica.Y_PISO
X_CORALINE = gato_canica.X_CORALINE
X_GATO = 590
MANO = (X_CORALINE + 14, Y_PISO - 42)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    escalera_otra.dibujar_escalera(lienzo)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    # LA CANICA QUE LATE EN SU MANO
    late = (math.sin(tiempo * 3) + 1) / 2
    detalles_ramas.luz(lienzo, MANO, 20, (200, 240, 210), int(20 + late * 40))
    pygame.draw.circle(lienzo, (20, 20, 26), MANO, 3)
    pygame.draw.circle(lienzo, (170, 230, 190), MANO, 2)

    # EL GATO, MUY DIGNO
    personajes.dibujar_gato(lienzo, X_GATO, Y_PISO, False, tiempo)

    # EL RESOPLIDO: "HMF"
    partes_ramas.vaho(lienzo, (X_GATO + 14, Y_PISO - 30), tiempo, True)
    partes_ramas.vaho(lienzo, (X_GATO + 14, Y_PISO - 30), tiempo + 0.3, True)

    if tiempo % 6 > 1:
        partes_ramas.globo_con_letras(lienzo, (X_CORALINE + 10, Y_PISO - 112), "¡GRACIAS!", (X_CORALINE + 10, Y_PISO - 62))

    mostrar(ventana, lienzo)
