"""FONDO DIBUJADO CON CODIGO: EL SALON MIENTRAS CORALINE APUNTA CON EL GATO."""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import orillas_oscuras, mostrar
from interfaz.fondos import salon_otro
from interfaz.fondos import puerta_pasillo

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    salon_otro.dibujar_salon(lienzo, "pasillo")
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_temblor(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA LUZ DE TODO EL CUARTO SUBE Y BAJA UN POCO, COMO SI LA CHIMENEA RESPIRARA."""

    fuerza = int((math.sin(tiempo * 5) + math.sin(tiempo * 7.3)) * 6 + 12)
    sombra = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    sombra.fill((10, 4, 8, max(0, fuerza)))
    lienzo.blit(sombra, (0, 0))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    salon_otro.dibujar_fuego(lienzo, tiempo)
    salon_otro.dibujar_bola_en_repisa(lienzo, tiempo)
    puerta_pasillo.dibujar_aire_frio(lienzo, tiempo)
    dibujar_temblor(lienzo, tiempo)

    mostrar(ventana, lienzo)
