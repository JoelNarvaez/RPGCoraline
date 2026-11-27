"""FONDO DIBUJADO CON CODIGO: COMO UN JUGUETE AL QUE SE LE ACABO LA CUERDA.

El estudio del otro padre (estudio_ramas.py) se queda en silencio. El otro
padre mira la pared, muy quieto y sin color, como un juguete de cuerda: en
la espalda tiene una llave de cuerda dorada que da su ultima media vuelta y
se detiene. Coraline ya va saliendo, a buscar al gato. Se usa en cap06_r14
("espejo": true, como cap06_n03).

Lo que se mueve: la llave de cuerda gira cada vez mas despacio hasta pararse
(ciclo de 6 s) y Coraline camina hacia la salida.
"""

import math

import pygame

from interfaz.fondos.pintura import orillas_oscuras, mostrar
from interfaz.fondos import estudio_ramas
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

X_PADRE = estudio_ramas.X_PADRE
X_CORALINE = 470
LLAVE = (X_PADRE + 26, 168)          # donde sale la llave de cuerda, en la espalda

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = estudio_ramas.crear_estudio(None, False, True)
    detalles_ramas.oscurecer(lienzo, (20, 20, 30, 50))
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_llave(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA LLAVE DE CUERDA: UNA VARILLA Y DOS OREJAS QUE GIRAN CADA VEZ MAS LENTO Y SE PARAN."""

    fase = min((tiempo % 6) / 3, 1)
    angulo = (1 - (1 - fase) ** 2) * math.pi          # da media vuelta frenando

    x, y = LLAVE
    pygame.draw.line(lienzo, (150, 120, 50), (x - 6, y), (x + 4, y), 3)

    ancho = int(abs(math.cos(angulo)) * 10) + 2
    for dy in (-1, 1):
        oreja = pygame.Rect(x + 4, y + dy * 6 - 5, ancho, 10)
        pygame.draw.ellipse(lienzo, detalles_ramas.COLOR_CONTORNO, oreja.inflate(2, 2))
        pygame.draw.ellipse(lienzo, (220, 180, 80), oreja)

    if fase < 1:
        detalles_ramas.luz(lienzo, (x + 8, y), 12, (255, 230, 150), 40)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    personajes.dibujar_botones(lienzo, personajes.ojos_otro_padre(X_PADRE), 0, True)
    dibujar_llave(lienzo, tiempo)

    rebote = int(abs(math.sin(tiempo * 5)) * 2)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, estudio_ramas.Y_PISO - rebote, False)

    mostrar(ventana, lienzo)
