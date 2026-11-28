"""FONDO DIBUJADO CON CODIGO: ALGO PEQUENO Y OSCURO SE ESCURRE POR LA ALFOMBRA.

El pasillo de noche (pasillo_noche.py). Coraline camina descalza hacia el
salon en penumbra. Una cosa pequena y negra, con un puntito rojo de ojo,
cruza corriendo por el piso desde la puerta de su cuarto hasta la entrada
del salon y se mete en lo oscuro. Coraline contiene la respiracion: se queda
quieta y le salen las rayitas del susto. Se usa en cap01_r07.

Lo que se mueve (ciclo de 5 s): la cosa que cruza con rayas de velocidad, el
susto de Coraline cuando pasa, las nubes de la ventana.
"""

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import pasillo_noche
from interfaz.fondos import detalles_ramas

Y_PISO = pasillo_noche.Y_PISO
X_CORALINE = pasillo_noche.X_CORALINE
SALON = pasillo_noche.SALON

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pasillo_noche.crear_fijo()

    return lienzo


def dibujar_cosa(lienzo: pygame.Surface, tiempo: float) -> bool:

    """UNA SOMBRITA NEGRA CON COLA Y UN OJO ROJO QUE CORRE AL SALON. REGRESA True MIENTRAS CRUZA."""

    fase = tiempo % 5
    if fase > 1.4:
        return False

    avance = fase / 1.4
    x = int(X_CORALINE + 30 + (SALON.centerx + 10 - X_CORALINE - 30) * avance)
    y = Y_PISO - 4 - (int(fase * 20) % 2)

    pygame.draw.ellipse(lienzo, (8, 6, 10), (x - 7, y - 4, 14, 6))
    pygame.draw.line(lienzo, (8, 6, 10), (x - 7, y - 1), (x - 15, y - 3))
    pygame.draw.rect(lienzo, (220, 40, 40), (x + 4, y - 3, 1, 1))
    detalles_ramas.lineas_movimiento(lienzo, x - 16, y - 8, 8, True, (90, 90, 120))

    return True


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    pasillo_noche.dibujar_nubes(lienzo, tiempo)

    if dibujar_cosa(lienzo, tiempo) or tiempo % 5 < 2.2:
        detalles_ramas.marca_sorpresa(lienzo, X_CORALINE + 2, Y_PISO - 94, (200, 210, 240))

    mostrar(ventana, lienzo)
