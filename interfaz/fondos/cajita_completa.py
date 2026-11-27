"""FONDO DIBUJADO CON CODIGO: LA AGUJA VUELVE SOLA A LA CAJITA.

El mismo acercamiento de aguja_cerca.py (el mantel y la cocina desenfocada),
pero la mano de Coraline ya no tiene nada: salio vacia del bolsillo del
impermeable. Sobre la mesa, la cajita vuelve a estar completa, con la aguja
en su lugar y un destello, como si nunca se hubiera movido. Se usa en
cap04_r19.

Lo que se mueve: los destellos de la cajita, el "?" sobre la mano vacia y
un hilito que se mece colgado de la aguja.
"""

import math

import pygame

from interfaz.fondos.pintura import orillas_oscuras, mostrar
from interfaz.fondos import aguja_cerca
from interfaz.fondos import detalles_ramas

CAJITA = (462, 214)
U = 4
BOLSILLO = pygame.Rect(566, 232, 74, 128)

CAPAS = {}


def dibujar_bolsillo(lienzo: pygame.Surface) -> None:

    """EL FRENTE DEL IMPERMEABLE AMARILLO, MUY DE CERCA, CON SU BOLSILLO Y UN BOTON."""

    pygame.draw.rect(lienzo, aguja_cerca.IMPERMEABLE, BOLSILLO)
    pygame.draw.rect(lienzo, aguja_cerca.IMPERMEABLE_SOMBRA, (BOLSILLO.x, BOLSILLO.y, 8, BOLSILLO.height))
    pygame.draw.rect(lienzo, aguja_cerca.IMPERMEABLE_SOMBRA, (BOLSILLO.x + 20, BOLSILLO.y + 40, 70, 6))
    pygame.draw.line(lienzo, (150, 110, 20), (BOLSILLO.x + 20, BOLSILLO.y + 46), (BOLSILLO.x + 20, BOLSILLO.bottom), 2)
    pygame.draw.circle(lienzo, (150, 110, 20), (BOLSILLO.x + 50, BOLSILLO.y + 18), 6)
    pygame.draw.circle(lienzo, aguja_cerca.IMPERMEABLE_SOMBRA, (BOLSILLO.x + 50, BOLSILLO.y + 18), 4)
    pygame.draw.line(lienzo, detalles_ramas.COLOR_CONTORNO, BOLSILLO.topleft, BOLSILLO.bottomleft, 2)


def crear_fijo() -> pygame.Surface:

    lienzo = aguja_cerca.crear_fondo_cerca().copy()

    rect = aguja_cerca.dibujar_cajita(lienzo, CAJITA[0], CAJITA[1], U, True)
    CAPAS["cajita"] = rect

    dibujar_bolsillo(lienzo)

    # LA MANO VACIA SALIENDO DEL BOLSILLO, CON LOS DEDOS ABIERTOS
    aguja_cerca.dibujar_mano(lienzo, 570, 204, 4)

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_destellos(lienzo: pygame.Surface, tiempo: float) -> None:

    """DESTELLOS EN CRUZ SOBRE LA AGUJA Y LOS BOTONES: "TODO EN SU LUGAR"."""

    caja = CAPAS["cajita"]
    puntos = [(caja.x + 8 * U, caja.y + 18 * U), (caja.x + 30 * U, caja.y + 10 * U), (caja.x + 12 * U, caja.y + 13 * U)]

    for i, (x, y) in enumerate(puntos):
        fuerza = math.sin(tiempo * 3 + i * 2)
        if fuerza > 0.2:
            largo = int(4 + fuerza * 6)
            pygame.draw.line(lienzo, (255, 255, 240), (x - largo, y), (x + largo, y), 2)
            pygame.draw.line(lienzo, (255, 255, 240), (x, y - largo), (x, y + largo), 2)
            detalles_ramas.luz(lienzo, (x, y), 16, (255, 250, 220), 50)


def dibujar_hilo(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN HILITO NEGRO QUE CUELGA DEL OJO DE LA AGUJA Y SE MECE."""

    caja = CAPAS["cajita"]
    ojo = (caja.x + 31 * U, caja.y + 10 * U)
    punta = (ojo[0] + 6 + int(math.sin(tiempo * 2) * 6), ojo[1] + 30)

    pygame.draw.line(lienzo, (30, 26, 32), ojo, punta, 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_hilo(lienzo, tiempo)
    dibujar_destellos(lienzo, tiempo)

    if tiempo % 3 < 2.2:
        detalles_ramas.letras(lienzo, "?", 580, 150, (250, 240, 220), 4)

    mostrar(ventana, lienzo)
