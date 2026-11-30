"""FONDO DIBUJADO CON CODIGO: EL GATO NEGRO ESPERA EN LA ESCALERA DE LA CASA."""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import orillas_oscuras, mostrar
from interfaz.fondos import regreso_niebla
from interfaz.fondos import niebla_spink
from interfaz.fondos import sala_actrices
from interfaz.fondos import personajes

Y_PISO = regreso_niebla.Y_PISO
X_CORALINE = 458
X_GATO = 528

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    regreso_niebla.dibujar_paisaje(lienzo)
    sala_actrices.dibujar_coraline(lienzo, X_CORALINE)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    regreso_niebla.dibujar_escondidas(lienzo, tiempo)
    regreso_niebla.dibujar_foco(lienzo, tiempo)

    # EL GATO SENTADO EN EL CAMINO, MIRANDO A CORALINE (A LA IZQUIERDA)
    personajes.dibujar_gato(lienzo, X_GATO, Y_PISO + 2, False, tiempo)

    niebla_spink.dibujar_niebla(lienzo, tiempo)

    mostrar(ventana, lienzo)
