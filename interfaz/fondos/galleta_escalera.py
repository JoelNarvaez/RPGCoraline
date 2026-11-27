"""FONDO DIBUJADO CON CODIGO: UNA GALLETA DURA Y LA ESCALERA DE REGRESO.

El pasillo de abajo (puerta_vecinas.py) de noche, con la puerta verde ya
cerrada: solo se ve la rayita de luz por debajo y, entre la puerta y el piso,
las naricitas de los perros celosos. Coraline sube sola la escalera hacia su
casa vacia, con la galleta dura que le regalaron en la mano. Se usa en
cap05_r23.

Lo que se mueve: Coraline sube un escalon y otro (en su lugar), las
naricitas olfatean y la luz de la rendija tiembla.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, brillo, orillas_oscuras, mostrar
from interfaz.fondos import puerta_vecinas
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = puerta_vecinas.Y_PISO
PUERTA = puerta_vecinas.PUERTA
ESCALON = 2                         # en que escalon va Coraline (los escalones miden 12 x 14)
X_CORALINE = 480 - ESCALON * 12 + 7
Y_CORALINE = Y_PISO - (ESCALON + 1) * 14

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    puerta_vecinas.dibujar_pasillo(lienzo)
    puerta_vecinas.dibujar_puerta(lienzo)

    pygame.draw.line(lienzo, (40, 34, 30), (470, 0), (470, 34))
    pygame.draw.circle(lienzo, (255, 230, 170), (470, 38), 4)

    detalles_ramas.oscurecer(lienzo, (10, 10, 40, 130))
    brillo(lienzo, (470, 60), 110, (255, 210, 140), 50)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_galleta(lienzo: pygame.Surface, x: int, y: int) -> None:

    """GALLETA REDONDA Y DURA, CON SUS PUNTITOS Y UNA GRIETA."""

    pygame.draw.circle(lienzo, detalles_ramas.COLOR_CONTORNO, (x, y), 5)
    pygame.draw.circle(lienzo, (190, 150, 90), (x, y), 4)
    for dx, dy in [(-2, -1), (1, 1), (2, -2)]:
        lienzo.set_at((x + dx, y + dy), (130, 90, 50))
    pygame.draw.line(lienzo, (120, 84, 50), (x - 3, y + 2), (x, y))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    # LA LUZ DE LA RENDIJA Y LAS NARICITAS QUE OLFATEAN DEBAJO DE LA PUERTA
    puerta_vecinas.dibujar_luz_rendija(lienzo)
    for i in range(2):
        if math.sin(tiempo * 3 + i * 2) > -0.3:
            x = PUERTA.x + 14 + i * 22 + int(math.sin(tiempo * 7 + i) * 1)
            pygame.draw.ellipse(lienzo, (20, 16, 20), (x, Y_PISO - 3, 7, 4))
            lienzo.set_at((x + 2, Y_PISO - 3), (120, 110, 120))

    # CORALINE SUBE: CADA PASO SE LEVANTA UN POQUITO
    paso = int(abs(math.sin(tiempo * 2.5)) * 3)
    sprite = personajes.sprite_coraline_chica(False)
    detalles_ramas.dibujar_sprite(lienzo, sprite, X_CORALINE, Y_CORALINE - paso)
    dibujar_galleta(lienzo, X_CORALINE - 14, Y_CORALINE - paso - 34)

    detalles_ramas.luz(lienzo, (X_CORALINE, Y_CORALINE - 40), 40, (255, 210, 150), 18)

    mostrar(ventana, lienzo)
