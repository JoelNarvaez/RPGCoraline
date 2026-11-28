"""FONDO DIBUJADO CON CODIGO: "LOS GATOS ACEPTAMOS QUE NOS CARGUEN. A VECES".

El descanso de la escalera (gato_canica.py). Coraline le pidio perdon al
gato. El gato, sentado muy derecho con la canica a
un lado, contesta "A VECES" y entrecierra los ojos (que en un gato es casi
una sonrisa). Un corazoncito sube entre los dos. Se usa en cap10_r14.

Lo que se mueve: el globo que sale, los ojos del gato, el corazoncito y la luz de la canica.
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import escalera_otra
from interfaz.fondos import gato_canica
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = gato_canica.Y_PISO
X_CORALINE = gato_canica.X_CORALINE
X_GATO = gato_canica.X_GATO
CANICA = gato_canica.CANICA

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    escalera_otra.dibujar_escalera(lienzo)
    detalles_ramas.luz(lienzo, CANICA, 50, (170, 110, 40), 60)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    personajes.dibujar_gato(lienzo, X_GATO, Y_PISO, False, tiempo)

    pygame.draw.circle(lienzo, (20, 20, 26), CANICA, 3)
    pygame.draw.circle(lienzo, (230, 200, 120), CANICA, 2)

    if tiempo % 6 > 1:
        partes_ramas.globo_con_letras(lienzo, (X_GATO - 10, Y_PISO - 72), "A VECES", (X_GATO - 6, Y_PISO - 40))

    fase = (tiempo * 0.4) % 1
    capa = pygame.Surface((8, 7), pygame.SRCALPHA)
    detalles_ramas.corazon(capa, 0, 0, (240, 120, 160, int(230 * (1 - fase))))
    lienzo.blit(capa, ((X_CORALINE + X_GATO) // 2 - 4, Y_PISO - 60 - int(fase * 30)))

    mostrar(ventana, lienzo)
