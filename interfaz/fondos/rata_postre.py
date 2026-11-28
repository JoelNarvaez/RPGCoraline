"""FONDO DIBUJADO CON CODIGO: LA RATA LE ARREBATA EL POSTRE Y SIGUE CANTANDO.

El otro cuarto (rata_cancion.py). La rata negra le arrebata el pedazo de
postre de los dedos con los dientes y se lo lleva corriendo hasta debajo del
baul; desde ahi sigue cantando (notitas que salen de lo oscuro y un ojo
rojo). Coraline se mira el dedo: no la mordio, pero casi ("!"). Se usa en
cap03_r25.

Lo que se mueve (ciclo de 5 s): la rata que corre con el postre y se esconde,
las notitas que salen de debajo del baul, el ojo rojo y el "!" del dedo.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, brillo, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import otro_cuarto
from interfaz.fondos import rata_cancion
from interfaz.fondos import sala_actrices
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = rata_cancion.Y_PISO
X_CORALINE = rata_cancion.X_CORALINE
BAUL = otro_cuarto.BAUL
DEDO = (X_CORALINE + 12, Y_PISO - 40)            # la mano de adelante del sprite de Coraline

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    otro_cuarto.dibujar_cuarto(lienzo, True)
    sala_actrices.dibujar_coraline(lienzo, X_CORALINE)

    # LA SOMBRA DEBAJO DEL BAUL, DONDE SE ESCONDE
    pygame.draw.rect(lienzo, (10, 8, 12), (BAUL.x + 2, BAUL.bottom - 3, BAUL.width - 4, 3))
    brillo(lienzo, otro_cuarto.PUERTA.center, 110, (255, 210, 150), 50)
    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 5

    lienzo = CAPAS["fijo"].copy()
    otro_cuarto.dibujar_dinosaurio(lienzo, tiempo)

    if fase < 1.5:
        avance = fase / 1.5
        x = int(DEDO[0] + 10 + (BAUL.centerx - DEDO[0] - 10) * avance)
        personajes.dibujar_rata_negra(lienzo, x, Y_PISO + 2, True, tiempo * 3, 2)
        pygame.draw.polygon(lienzo, (240, 200, 210), [(x + 16, Y_PISO - 14), (x + 24, Y_PISO - 14), (x + 24, Y_PISO - 20)])
        detalles_ramas.lineas_movimiento(lienzo, x - 30, Y_PISO - 20, 16, True, (220, 210, 220))
    else:
        rata_cancion.dibujar_notas(lienzo, tiempo)
        if math.sin(tiempo * 2) > -0.5:
            pygame.draw.rect(lienzo, (230, 40, 40), (BAUL.centerx + 4, BAUL.bottom - 2, 2, 1))

    if fase < 3:
        detalles_ramas.letras(lienzo, "!", DEDO[0] + 2, DEDO[1] - 18, (250, 220, 120), 2)

    mostrar(ventana, lienzo)
