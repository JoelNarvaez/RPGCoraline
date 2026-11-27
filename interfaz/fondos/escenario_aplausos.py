"""FONDO DIBUJADO CON CODIGO: LOS PERROS APLAUDEN Y LAS ACTRICES TOMAN A CORALINE DE LAS MANOS.

El mismo escenario de escenario_coraline.py, pero ya con luz calida: las dos
actrices jovenes se pegaron a Coraline y le tienen tomadas las manos para
que siga en la obra. Sus manos son blancas y frias, como de porcelana (les
brilla un destello helado). Abajo, todos los perros aplauden a la vez.
Se usa en cap04_r12.

Lo que se mueve: los aplausos de los perros, el destello frio de las manos
y los focos del arco.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import teatro_vecinas
from interfaz.fondos import teatro_funcion
from interfaz.fondos import teatro_ramas
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

X_CORALINE = 514
X_SPINK = 474
X_FORCIBLE = 556
Y = teatro_ramas.Y_ESCENARIO

PORCELANA = (240, 244, 250)

CAPAS = {}


def manos() -> list:

    """DONDE SE TOCAN LAS MANOS: (MANO DE LA ACTRIZ, MANO DE CORALINE)."""

    return [((X_SPINK + 14, Y - 50), (X_CORALINE - 13, Y - 34)),
            ((X_FORCIBLE - 14, Y - 50), (X_CORALINE + 13, Y - 34))]


def crear_fijo() -> pygame.Surface:

    lienzo = teatro_vecinas.crear_fijo().copy()
    teatro_vecinas.dibujar_luces_fijas(lienzo)

    personajes.dibujar_spink_joven(lienzo, X_SPINK, Y)
    personajes.dibujar_forcible_joven(lienzo, X_FORCIBLE, Y)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y, True)

    # LOS BRAZOS DE LAS ACTRICES ESTIRADOS HASTA LAS MANOS DE CORALINE
    for actriz, coraline in manos():
        pygame.draw.line(lienzo, detalles_ramas.COLOR_CONTORNO, actriz, coraline, 4)
        pygame.draw.line(lienzo, PORCELANA, actriz, coraline, 2)
        pygame.draw.circle(lienzo, detalles_ramas.COLOR_CONTORNO, coraline, 4)
        pygame.draw.circle(lienzo, PORCELANA, coraline, 3)

    return lienzo


def dibujar_frio(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN DESTELLO AZULITO QUE RECORRE LAS MANOS DE PORCELANA."""

    for i, (actriz, coraline) in enumerate(manos()):

        fase = (tiempo * 0.8 + i * 0.5) % 1
        x = int(actriz[0] + (coraline[0] - actriz[0]) * fase)
        y = int(actriz[1] + (coraline[1] - actriz[1]) * fase)

        pygame.draw.line(lienzo, (200, 230, 255), (x - 2, y), (x + 2, y))
        pygame.draw.line(lienzo, (200, 230, 255), (x, y - 2), (x, y + 2))

        detalles_ramas.luz(lienzo, coraline, 10, (180, 220, 255), 30 + int(math.sin(tiempo * 4) * 10))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    teatro_vecinas.dibujar_focos(lienzo, tiempo)
    teatro_ramas.dibujar_perros(lienzo, tiempo, True)
    teatro_funcion.dibujar_aplausos(lienzo, tiempo)
    dibujar_frio(lienzo, tiempo)

    mostrar(ventana, lienzo)
