"""FONDO DIBUJADO CON CODIGO: AL GATO NO LE GUSTAN LOS NOMBRES.

La misma conversacion de gato_dialogo, pero el gato ya le dio la espalda a
Coraline: mira hacia el otro lado del muro y hace como que se va. Encima de
el, una nube con una etiqueta de nombre tachada (los nombres son para la
gente que no sabe quien es) y una venita de enojo. Se usa en cap04_r02.

Lo que se mueve: el gato se aleja unos pasos por el muro y regresa, la cola
se le sacude y la venita de enojo late.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import exterior_gato
from interfaz.fondos import gato_dialogo
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_MURO = gato_dialogo.Y_GATO
X_GATO = 540
NUBE = (480, 108, 92, 62)

CAPAS = {}


def dibujar_etiqueta(lienzo: pygame.Surface, x: int, y: int) -> None:

    """UNA ETIQUETA DE NOMBRE CON SU HILO, GARABATOS Y UNA X ROJA ENCIMA."""

    pygame.draw.polygon(lienzo, (236, 214, 170), [(x, y + 6), (x + 8, y), (x + 40, y), (x + 40, y + 20),
                                                 (x + 8, y + 20), (x, y + 14)])
    pygame.draw.circle(lienzo, (120, 90, 70), (x + 7, y + 10), 2)
    pygame.draw.line(lienzo, (180, 60, 60), (x + 7, y + 10), (x - 4, y + 2))

    for i in range(2):
        pygame.draw.line(lienzo, (90, 80, 90), (x + 14, y + 7 + i * 6), (x + 34 - i * 6, y + 7 + i * 6))

    pygame.draw.line(lienzo, (200, 40, 50), (x + 4, y - 4), (x + 42, y + 24), 3)
    pygame.draw.line(lienzo, (200, 40, 50), (x + 42, y - 4), (x + 4, y + 24), 3)


def crear_fijo() -> pygame.Surface:

    lienzo = gato_dialogo.crear_fijo().copy()

    detalles_ramas.nube(lienzo, NUBE, (X_GATO + 10, Y_MURO - 74))
    dibujar_etiqueta(lienzo, NUBE[0] + 24, NUBE[1] + 20)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    exterior_gato.dibujar_luces(lienzo, tiempo)

    # SE ALEJA UNOS PASOS Y SE DETIENE, MIRANDO HACIA EL OTRO LADO
    paso = (math.sin(tiempo * 0.7) + 1) / 2
    x = X_GATO + int(paso * 40)
    personajes.dibujar_gato(lienzo, x, Y_MURO - int(abs(math.sin(tiempo * 6)) * paso * 2), True, tiempo)

    if math.sin(tiempo * 4) > -0.3:
        detalles_ramas.marca_enojo(lienzo, x + 24, Y_MURO - 70)

    mostrar(ventana, lienzo)
