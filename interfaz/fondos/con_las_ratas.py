"""FONDO DIBUJADO CON CODIGO: "UNA ESTA ARRIBA, CON LAS RATAS".

El sotano con lo que queda del otro padre (padre_derretido.py). Se le escapa
la pista: en su nube se ve una rata negra con una canica que brilla como
estrella. Enseguida se asusta y sus brazos blandos empiezan
a moverse solos, buscando a Coraline. Se usa en cap09_r12.

Lo que se mueve (ciclo de 7 s): primero la nube con la rata y la canica que
destella; luego el susto y los brazos que
tantean el aire.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import sotano
from interfaz.fondos import padre_derretido
from interfaz.fondos import detalles_ramas

Y_PISO = padre_derretido.Y_PISO
X_PADRE = padre_derretido.X_PADRE
ALTO_PADRE = padre_derretido.ALTO_PADRE
CARA = (X_PADRE - 6, Y_PISO - ALTO_PADRE - 8)
NUBE = pygame.Rect(410, 130, 66, 46)

CAPAS = {}


def dibujar_nube_rata(lienzo: pygame.Surface, tiempo: float) -> None:

    detalles_ramas.nube(lienzo, NUBE, (CARA[0] + 2, CARA[1] - 10))
    x, y = NUBE.centerx, NUBE.bottom - 10
    personajes.dibujar_rata_negra(lienzo, x, y, True, tiempo)

    canica = (x + 14, y - 8)
    pygame.draw.circle(lienzo, (20, 20, 26), canica, 4)
    pygame.draw.circle(lienzo, (180, 230, 200), canica, 3)
    if math.sin(tiempo * 5) > 0.3:
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            pygame.draw.line(lienzo, (255, 250, 210), (canica[0] + dx * 5, canica[1] + dy * 5),
                             (canica[0] + dx * 8, canica[1] + dy * 8))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = padre_derretido.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 7

    lienzo = CAPAS["fijo"].copy()
    sotano.dibujar_foco(lienzo, tiempo)

    if fase < 3.5:
        sotano.dibujar_padre_derretido(lienzo, X_PADRE, Y_PISO, tiempo, ALTO_PADRE, False, 1)
        dibujar_nube_rata(lienzo, tiempo)
    else:
        # SE ASUSTA Y SUS BRAZOS SE MUEVEN SOLOS
        sotano.dibujar_padre_derretido(lienzo, X_PADRE, Y_PISO, tiempo, ALTO_PADRE, True, 1)
        detalles_ramas.marca_sorpresa(lienzo, CARA[0], CARA[1] - 14)

    mostrar(ventana, lienzo)
