"""FONDO DIBUJADO CON CODIGO: LA MAMA MIRA LA PIEDRA A CONTRALUZ.

La sala de la tele (tele_ramas.py). La mama, ahora mirando hacia la ventana,
sostiene la piedra con agujero frente a la luz: por el agujero pasa un rayito
de luz que cae en el piso, junto a Coraline. "Que bonita". Coraline la mira; la mama se la va a
devolver y le pide que la cuide. Se usa en cap02_r26.

Lo que se mueve: el rayo de luz que pasa por el agujero (late), motitas de
polvo dentro del rayo, el destello verde de la piedra.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import sala_tele
from interfaz.fondos import personajes
from interfaz.fondos import partes_ramas
from interfaz.fondos import tele_ramas
from interfaz.fondos import piedra

Y_PISO = tele_ramas.Y_PISO
X_MAMA = 540
X_CORALINE = 456
MANOS = personajes.manos_mama(X_MAMA, Y_PISO + 10, False, 1)
PIEDRA = (MANOS[0], MANOS[1] - 6)                 # en las manos de la mama
VENTANA = sala_tele.VENTANA

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = tele_ramas.crear_sala(True, X_CORALINE, False, X_MAMA, False)

    piedra.dibujar_piedra(lienzo, PIEDRA[0], PIEDRA[1], 2, 4, 0)

    return lienzo


def dibujar_rayo(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA LUZ DE LA VENTANA PASA POR EL AGUJERO Y CAE EN EL PISO COMO UN RAYITO."""

    fuerza = 40 + int((math.sin(tiempo * 1.5) + 1) * 25)
    piso = (X_CORALINE + 26, Y_PISO + 6)

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(capa, (255, 250, 220, fuerza), [(PIEDRA[0] - 1, PIEDRA[1] - 1), (PIEDRA[0] + 1, PIEDRA[1] + 1),
                                                        (piso[0] + 6, piso[1]), (piso[0] - 6, piso[1])])
    pygame.draw.ellipse(capa, (255, 250, 220, fuerza), (piso[0] - 8, piso[1] - 2, 16, 5))
    lienzo.blit(capa, (0, 0))

    for i in range(4):
        k = ((tiempo * 0.2 + i / 4) % 1)
        x = int(PIEDRA[0] + (piso[0] - PIEDRA[0]) * k) + int(math.sin(tiempo + i) * 2)
        y = int(PIEDRA[1] + (piso[1] - PIEDRA[1]) * k)
        lienzo.set_at((x, y), (255, 255, 240))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    dibujar_rayo(lienzo, tiempo)

    if math.sin(tiempo * 2.5) > 0.5:
        partes_ramas.chispas(lienzo, PIEDRA, 10, tiempo, (200, 255, 230), 5)

    mostrar(ventana, lienzo)
