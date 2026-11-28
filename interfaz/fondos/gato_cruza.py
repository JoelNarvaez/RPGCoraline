"""FONDO DIBUJADO CON CODIGO: UN GATO NEGRO CRUZA LA NIEBLA SIN HACER RUIDO.

El jardin con niebla de regreso_niebla.py, casi todo blanco: Coraline ya no
sabe donde quedo la casa. Un gato negro grande cruza frente a ella de lado a
lado, sin hacer ruido; a medio camino se detiene, la mira de reojo (le
brillan los ojos) y sigue, como si supiera adonde va. Se usa en cap02_r07.

Lo que se mueve (ciclo de 8 s): el gato que camina, se para a mirarla y
sigue; la niebla que corre y Coraline que lo sigue con la mirada (signo de
pregunta).
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import regreso_niebla
from interfaz.fondos import niebla_spink
from interfaz.fondos import sala_actrices
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = regreso_niebla.Y_PISO
X_CORALINE = 452

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    regreso_niebla.dibujar_paisaje(lienzo)
    detalles_ramas.oscurecer(lienzo, (236, 238, 242, 170))
    sala_actrices.dibujar_coraline(lienzo, X_CORALINE)
    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 8

    lienzo = CAPAS["fijo"].copy()

    # CAMINA DE DERECHA A IZQUIERDA (FRENTE A CORALINE), SE PARA A LA MITAD Y SIGUE
    if fase < 2:
        x = 660 - int(fase / 2 * 120)
    elif fase < 4:
        x = 540
    else:
        x = 540 - int((fase - 4) / 3 * 200)

    pisada = int(abs(math.sin(tiempo * 8)) * 2) if fase < 2 or fase > 4 else 0
    personajes.dibujar_gato(lienzo, x, Y_PISO + 8 - pisada, False, tiempo)

    niebla_spink.dibujar_niebla(lienzo, tiempo)

    if 2 < fase < 4:
        detalles_ramas.letras(lienzo, "?", X_CORALINE + 2, Y_PISO - 112, (90, 90, 110), 2)

    mostrar(ventana, lienzo)
