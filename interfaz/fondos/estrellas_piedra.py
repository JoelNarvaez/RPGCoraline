"""FONDO DIBUJADO CON CODIGO: LAS PRIMERAS ESTRELLAS, VISTAS POR LA PIEDRA: DE VERDAD.

El claro con el pozo tapado de tablas (pozo_tablas.py), ya de noche: salen
las primeras estrellas sobre la casa con las ventanas prendidas. Coraline,
parada junto al pozo, levanta la piedra con agujero hacia el cielo. En
grande, la piedra: por su agujero se ve una estrella igualita, brillante y
de verdad (no se vuelve gris como lo del otro mundo). Coraline sonrie. Se
usa en cap13_r17.

Lo que se mueve: las estrellas que titilan, la estrella del agujero que
brilla con destellos, la piedra que se mece un poquito y las luciernagas.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import pozo_tablas
from interfaz.fondos import piedra
from interfaz.fondos import pozo_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = pozo_tablas.Y_PISO
X_CORALINE = pozo_tablas.POZO[0] + 70
CENTRO = (540, 110)
RADIO = 34

CAPAS = {}


def dibujar_estrella(lienzo: pygame.Surface, centro: tuple, tamano: int, color: tuple) -> None:

    x, y = centro
    pygame.draw.polygon(lienzo, color, [(x, y - tamano), (x + tamano // 4, y - tamano // 4), (x + tamano, y),
                                        (x + tamano // 4, y + tamano // 4), (x, y + tamano), (x - tamano // 4, y + tamano // 4),
                                        (x - tamano, y), (x - tamano // 4, y - tamano // 4)])


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        lienzo = pozo_ramas.atardecer("noche")
        pozo_ramas.coraline_brazo(lienzo, X_CORALINE, Y_PISO + 10, False, (X_CORALINE - 12, Y_PISO - 76))
        CAPAS["fijo"] = lienzo

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    for k in range(8):
        if math.sin(tiempo * 3 + k * 1.7) > 0.5:
            lienzo.set_at(((k * 89) % 640, (k * 37) % 190), (255, 255, 255))
    pozo_tablas.dibujar_luciernagas(lienzo, tiempo)
    piedra.dibujar_piedra(lienzo, X_CORALINE - 12, Y_PISO - 80, 3, 3, 0)

    # LA PIEDRA EN GRANDE, CON LA ESTRELLA EN EL AGUJERO
    mece = int(math.sin(tiempo * 1.2) * 3)
    centro = (CENTRO[0] + mece, CENTRO[1])
    pygame.draw.circle(lienzo, (14, 16, 40), centro, RADIO)
    detalles_ramas.luz(lienzo, centro, RADIO, (200, 210, 255), 80)
    brilla = 10 + int(abs(math.sin(tiempo * 2)) * 6)
    dibujar_estrella(lienzo, centro, brilla, (255, 250, 210))
    dibujar_estrella(lienzo, centro, brilla // 2, (255, 255, 255))
    piedra.dibujar_piedra(lienzo, centro[0], centro[1], RADIO, 16, 40)

    detalles_ramas.corazon(lienzo, X_CORALINE - 4, Y_PISO - 110 + int(math.sin(tiempo * 2) * 2), (236, 120, 140))

    mostrar(ventana, lienzo)
