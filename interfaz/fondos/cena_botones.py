"""FONDO DIBUJADO CON CODIGO: "PIENSALO MIENTRAS CENAS".

La cocina de cocina_propuesta.py, pero la otra madre ya no esta detras de la
mesa: se acerco a Coraline y le acaricia el pelo con su mano larga. La mesa
quedo a la derecha, servida para cenar, con la cajita de los botones abierta
junto al plato. Se usa en cap04_r05.

Lo que se mueve: la mano de la otra madre acaricia el pelo de Coraline, el
vapor de la cena, la flama de la vela y los botones de la otra madre.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import cocina_propuesta
from interfaz.fondos import sala_actrices
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = cocina_propuesta.Y_PISO
X_CORALINE = 452
X_MADRE = 494
DX_MESA = 74                     # la mesa de cocina_propuesta, movida a la derecha
PLATO = (cocina_propuesta.X_MESA + DX_MESA - 32, 228)

PIEL_OTRA = (236, 226, 220)

CAPAS = {}


def dibujar_cena(lienzo: pygame.Surface) -> None:

    """UN PLATO CON POLLO ASADO Y CHICHAROS JUNTO A LA CAJITA."""

    x, y = PLATO
    pygame.draw.ellipse(lienzo, (210, 206, 200), (x - 13, y - 3, 26, 8))
    pygame.draw.ellipse(lienzo, (246, 244, 238), (x - 12, y - 4, 24, 7))
    pygame.draw.ellipse(lienzo, (176, 96, 46), (x - 7, y - 8, 12, 7))
    pygame.draw.ellipse(lienzo, (214, 140, 70), (x - 5, y - 8, 6, 3))
    for dx in (5, 8):
        pygame.draw.circle(lienzo, (100, 170, 80), (x + dx, y - 2), 1)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    cocina_propuesta.dibujar_pared(lienzo)
    cocina_propuesta.dibujar_piso(lienzo)
    cocina_propuesta.dibujar_ventana(lienzo)
    cocina_propuesta.dibujar_alacenas(lienzo)
    cocina_propuesta.dibujar_ollas(lienzo)
    cocina_propuesta.dibujar_iluminacion(lienzo)

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "normal")
    pegar_con_contorno(lienzo, capa)

    sala_actrices.dibujar_coraline(lienzo, X_CORALINE, True)

    detalles_ramas.desplazado(lienzo, cocina_propuesta.dibujar_mesa, DX_MESA)
    detalles_ramas.desplazado(lienzo, cocina_propuesta.dibujar_cajita_botones, DX_MESA, 0)
    dibujar_cena(lienzo)

    brillo(lienzo, (X_CORALINE + 20, 200), 90, (255, 200, 150), 24)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_caricia(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL BRAZO DE LA OTRA MADRE BAJA HASTA LA CABEZA DE CORALINE Y LA MANO VA Y VIENE."""

    hombro = (X_MADRE - 8, 160)
    vaiven = int(math.sin(tiempo * 2) * 5)
    mano = (X_CORALINE + 4 + vaiven, Y_PISO - 92)

    pygame.draw.line(lienzo, detalles_ramas.COLOR_CONTORNO, hombro, mano, 5)
    pygame.draw.line(lienzo, (70, 40, 44), hombro, mano, 3)

    pygame.draw.ellipse(lienzo, detalles_ramas.COLOR_CONTORNO, (mano[0] - 7, mano[1] - 3, 15, 8))
    pygame.draw.ellipse(lienzo, PIEL_OTRA, (mano[0] - 6, mano[1] - 2, 13, 6))

    for i in range(3):
        pygame.draw.line(lienzo, PIEL_OTRA, (mano[0] - 6 + i * 4, mano[1] + 2), (mano[0] - 7 + i * 4, mano[1] + 7))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    detalles_ramas.desplazado(lienzo, lambda capa: cocina_propuesta.dibujar_flama(capa, tiempo), DX_MESA)
    sala_actrices.dibujar_vapor(lienzo, PLATO[0], PLATO[1] - 8, tiempo)
    dibujar_caricia(lienzo, tiempo)
    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)

    mostrar(ventana, lienzo)
