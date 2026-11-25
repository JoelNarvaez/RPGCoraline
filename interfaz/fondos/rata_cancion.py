"""FONDO DIBUJADO CON CODIGO: UNA RATA NEGRA CANTA EN EL OTRO CUARTO.

El otro cuarto de otro_cuarto.py (con sus juguetes que se mueven solos), sin
el otro padre. Coraline siguio a una de las ratas negras hasta el pie de la
cama. La rata da saltitos, la mira con su ojo rojo y le canta
una cancioncita chillona que no se entiende. Se usa en cap03_r24 y
cap03_r25.

La rata es la de personajes.py, al doble de tamano.

Lo que se mueve: la rata (patas y cola), las notitas de su cancion, el
dinosaurio que vuela y las otras ratas que se asoman.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mezclar, brillo, orillas_oscuras, mostrar
from interfaz.fondos import otro_cuarto
from interfaz.fondos import sala_actrices
from interfaz.fondos import personajes

Y_PISO = otro_cuarto.Y_PISO
X_CORALINE = 470
X_RATA = 540

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    otro_cuarto.dibujar_cuarto(lienzo, False)
    sala_actrices.dibujar_coraline(lienzo, X_CORALINE)

    brillo(lienzo, otro_cuarto.PUERTA.center, 110, (255, 210, 150), 50)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_notas(lienzo: pygame.Surface, tiempo: float) -> None:

    """NOTITAS ROJAS Y NEGRAS QUE SALEN DE LA RATA Y SUBEN EN ZIGZAG."""

    for k in range(4):

        fase = (tiempo * 0.5 + k / 4) % 1
        x = X_RATA - 6 - int(fase * 30) + int(math.sin(tiempo * 5 + k) * 3)
        y = Y_PISO - 30 - int(fase * 60)
        color = mezclar((220, 50, 60) if k % 2 else (30, 24, 34), otro_cuarto.COLOR_PARED, fase)

        pygame.draw.rect(lienzo, color, (x, y, 3, 2))
        pygame.draw.line(lienzo, color, (x + 2, y), (x + 2, y - 6))
        pygame.draw.line(lienzo, color, (x + 2, y - 6), (x + 5, y - 5))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    otro_cuarto.dibujar_ratas(lienzo, tiempo)
    otro_cuarto.dibujar_dinosaurio(lienzo, tiempo)

    # LA RATA QUE CANTA: DA SALTITOS AL RITMO DE SU CANCION, MIRANDO A CORALINE
    salto = int(abs(math.sin(tiempo * 5)) * 3)
    personajes.dibujar_rata_negra(lienzo, X_RATA, Y_PISO + 4 - salto, False, tiempo, 2)

    dibujar_notas(lienzo, tiempo)

    mostrar(ventana, lienzo)
