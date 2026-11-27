"""FONDO DIBUJADO CON CODIGO: EL OTRO PADRE SE TAPA LA CARA.

El estudio del otro padre (estudio_ramas.py). Quiso contestar, pero no le
salio la voz: mira asustado hacia la puerta y se tapa la cara con las manos.
Entre los dedos, sus botones brillan como si lloraran, y unas gotitas de luz
le resbalan por la cara. Coraline lo mira, preocupada. Se usa en cap06_r03
("espejo": true, como cap06_n03).

Lo que se mueve: los destellos de los botones entre los dedos, las gotitas
que caen, la lampara que titila y el polvo del estudio.
"""

import math

import pygame

from interfaz.fondos.pintura import orillas_oscuras, mostrar
from interfaz.fondos import estudio_otro_padre
from interfaz.fondos import estudio_ramas
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

X_PADRE = estudio_ramas.X_PADRE
X_CORALINE = 456

CAPAS = {}


def dibujar_manos(lienzo: pygame.Surface) -> None:

    """LOS DOS BRAZOS SUBEN DESDE LOS HOMBROS Y LAS MANOS TAPAN LOS LENTES."""

    for lado in (-1, 1):
        manga = personajes.PADRE_BATA if lado < 0 else personajes.PADRE_BATA_SOMBRA
        hombro = (X_PADRE + lado * 14, 166)
        codo = (X_PADRE + lado * 22, 180)
        mano = (X_PADRE + lado * 5, 138)

        pygame.draw.line(lienzo, detalles_ramas.COLOR_CONTORNO, hombro, codo, 9)
        pygame.draw.line(lienzo, manga, hombro, codo, 7)
        pygame.draw.line(lienzo, detalles_ramas.COLOR_CONTORNO, codo, mano, 8)
        pygame.draw.line(lienzo, manga, codo, mano, 6)

        pygame.draw.ellipse(lienzo, detalles_ramas.COLOR_CONTORNO, (mano[0] - 6, mano[1] - 9, 13, 16))
        pygame.draw.ellipse(lienzo, personajes.PADRE_PIEL, (mano[0] - 5, mano[1] - 8, 11, 14))
        for i in range(3):
            pygame.draw.line(lienzo, personajes.PADRE_PIEL_SOMBRA, (mano[0] - 4, mano[1] - 5 + i * 4), (mano[0] + 4, mano[1] - 5 + i * 4))


def crear_fijo() -> pygame.Surface:

    lienzo = estudio_ramas.crear_estudio(X_CORALINE, True)
    dibujar_manos(lienzo)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_lagrimas(lienzo: pygame.Surface, tiempo: float) -> None:

    """DESTELLOS ENTRE LOS DEDOS (LOS BOTONES) Y GOTITAS DE LUZ QUE BAJAN."""

    for i, (x, y) in enumerate(personajes.ojos_otro_padre(X_PADRE)):

        if math.sin(tiempo * 4 + i * 2) > 0.2:
            pygame.draw.line(lienzo, (255, 255, 240), (x - 3, y), (x + 3, y))
            pygame.draw.line(lienzo, (255, 255, 240), (x, y - 3), (x, y + 3))

        fase = (tiempo * 0.7 + i * 0.5) % 1
        gota = (x + (i * 2 - 1) * 4, y + 8 + int(fase * 20))
        pygame.draw.circle(lienzo, (210, 230, 255), gota, 2)
        detalles_ramas.luz(lienzo, gota, 6, (220, 240, 255), 60)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    estudio_otro_padre.dibujar_polvo(lienzo, tiempo)
    estudio_otro_padre.dibujar_lampara(lienzo, tiempo)
    dibujar_lagrimas(lienzo, tiempo)

    if tiempo % 3 < 2:
        detalles_ramas.gotita(lienzo, X_CORALINE - 12, estudio_ramas.Y_PISO - 84)

    mostrar(ventana, lienzo)
