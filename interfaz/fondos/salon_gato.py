"""FONDO DIBUJADO CON CODIGO: EL SALON MIENTRAS CORALINE APUNTA CON EL GATO.

Es el fondo del minijuego cap11_m01: el salon de la otra madre (salon_otro.py)
con la puerta pequena abierta al pasillo. La otra madre y el gato los dibuja
el minijuego encima (ella va de un lado a otro y el jugador arrastra al gato),
asi que aqui solo esta el cuarto. Todo esta tenso: la luz de la chimenea
tiembla y la bola de nieve brilla en la repisa.

Lo que se mueve: el fuego, la bola de nieve, la luz que tiembla y el aire
frio que sale del pasillo.
"""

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
