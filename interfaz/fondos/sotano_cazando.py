"""FONDO DIBUJADO CON CODIGO: EL OTRO PADRE YA NO PUEDE RESISTIR LA ORDEN."""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import sotano

AVANCE_CORALINE = 0.35

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    sotano.dibujar_sotano(lienzo)

    pie = sotano.punto_escalera(AVANCE_CORALINE)
    personajes.dibujar_coraline_chica(lienzo, pie[0], pie[1], True)

    orillas_oscuras(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    sotano.dibujar_foco(lienzo, tiempo)
    x = 450 + int(math.sin(tiempo * 0.5) * 50)
    sotano.dibujar_padre_derretido(lienzo, x, sotano.Y_PISO, tiempo, 88, True, 1)

    mostrar(ventana, lienzo)
