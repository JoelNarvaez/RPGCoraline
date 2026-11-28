"""FONDO DIBUJADO CON CODIGO: "LOS GUARDA DONDE NADIE MIRA DOS VECES".

El sotano con lo que queda del otro padre (padre_derretido.py), ya con un
solo boton. Balbucea que no sabe donde estan los papas de Coraline: en su
nube se ve un ojo que mira una vez... y luego se cierra (nadie mira dos
veces). Se le cae otro pedazo de cara, que gotea al piso. Se usa en
cap09_r04.

Lo que se mueve: la nube (el ojo mira, parpadea y se queda cerrado; ciclo de
5 s), el pedazo de cara que escurre y cae, la masa que tiembla y el foco.
"""

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import sotano
from interfaz.fondos import padre_derretido
from interfaz.fondos import detalles_ramas

Y_PISO = padre_derretido.Y_PISO
X_PADRE = padre_derretido.X_PADRE
ALTO_PADRE = padre_derretido.ALTO_PADRE
CARA = (X_PADRE - 6, Y_PISO - ALTO_PADRE - 8)
NUBE = pygame.Rect(410, 132, 64, 44)

CAPAS = {}


def dibujar_ojo(lienzo: pygame.Surface, tiempo: float) -> None:

    """EN LA NUBE: UN OJO ABIERTO QUE MIRA A LOS LADOS, PARPADEA Y SE QUEDA CERRADO."""

    fase = tiempo % 5
    x, y = NUBE.centerx, NUBE.centery

    if fase < 2.6:
        pygame.draw.ellipse(lienzo, (250, 250, 246), (x - 12, y - 6, 24, 12))
        pygame.draw.ellipse(lienzo, (60, 50, 60), (x - 12, y - 6, 24, 12), 1)
        mira = -4 if fase < 1.3 else 4
        pygame.draw.circle(lienzo, (90, 130, 170), (x + mira, y), 4)
        pygame.draw.circle(lienzo, (20, 20, 30), (x + mira, y), 2)
    else:
        pygame.draw.arc(lienzo, (60, 50, 60), (x - 12, y - 8, 24, 12), 3.4, 6.0, 2)
        for dx in (-8, -2, 4, 10):
            pygame.draw.line(lienzo, (60, 50, 60), (x + dx - 2, y + 2), (x + dx - 3, y + 5))


def dibujar_pedazo(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN PEDAZO DE LA CARA SE ESTIRA COMO MASA, SE DESPRENDE Y CAE AL PISO (CICLO DE 4 s)."""

    fase = (tiempo % 4) / 4
    x = CARA[0] + 8

    if fase < 0.6:
        largo = int(fase / 0.6 * 10)
        pygame.draw.line(lienzo, sotano.COLOR_MASA, (x, CARA[1] + 4), (x, CARA[1] + 4 + largo), 3)
        pygame.draw.circle(lienzo, sotano.COLOR_MASA, (x, CARA[1] + 5 + largo), 2)
        return

    caida = (fase - 0.6) / 0.4
    y = CARA[1] + 16 + int(caida * caida * (Y_PISO - CARA[1] - 16))
    if y < Y_PISO - 2:
        pygame.draw.circle(lienzo, sotano.COLOR_MASA, (x, y), 2)
    else:
        pygame.draw.ellipse(lienzo, sotano.COLOR_MASA_SOMBRA, (x - 5, Y_PISO - 2, 10, 3))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = padre_derretido.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    sotano.dibujar_foco(lienzo, tiempo)
    sotano.dibujar_padre_derretido(lienzo, X_PADRE, Y_PISO, tiempo, ALTO_PADRE, False, 1)
    dibujar_pedazo(lienzo, tiempo)

    detalles_ramas.nube(lienzo, NUBE, (CARA[0] + 2, CARA[1] - 10))
    dibujar_ojo(lienzo, tiempo)

    mostrar(ventana, lienzo)
