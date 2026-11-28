"""FONDO DIBUJADO CON CODIGO: LOS TRES CONSEJOS DE LOS FANTASMAS.

El hueco de hueco_espejo.py visto de cerca (al doble). Los tres hablan a la
vez y cada uno deja su consejo en un globo con dibujo: un plato de comida
tachado (no comas nada que ella te de), una sonrisa roja tachada (no le
creas cuando sonrie) y un trofeo con una mano de dedos largos encima (ella
siempre juega para ganar). Coraline se lo graba con cara seria. Se usa en
cap07_r16.

Lo que se mueve: los globos salen uno por uno y luego los tres juntos
(ciclo de 7 s); el trofeo brilla y los fantasmas flotan.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = hueco_espejo.Y_PISO
X_CORALINE = 502
FANTASMAS = [("cofia", 550, 196), ("capa", 582, 186), ("pequeno", 466, 216)]
GLOBOS = [(534, 168), (574, 152), (490, 184)]
ACERCAMIENTO = (280, 135)

ROJO = detalles_ramas.COLOR_ENOJO

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    hueco_espejo.dibujar_hueco(lienzo, 0.35)

    for quien, x, y in FANTASMAS:
        detalles_ramas.luz(lienzo, (x, y + 34), 40, (190, 206, 246), 32)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    return lienzo


def tache(lienzo: pygame.Surface, x: int, y: int) -> None:

    pygame.draw.line(lienzo, ROJO, (x - 6, y - 5), (x + 6, y + 5), 2)
    pygame.draw.line(lienzo, ROJO, (x + 6, y - 5), (x - 6, y + 5), 2)


def dibujar_plato(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.ellipse(capa, (246, 242, 236), (x - 7, y - 2, 14, 7))
    pygame.draw.ellipse(capa, (200, 120, 70), (x - 4, y - 4, 8, 5))            # el pollo
    pygame.draw.line(capa, (180, 180, 190), (x + 8, y - 4), (x + 8, y + 4))   # el tenedor
    pegar_con_contorno(lienzo, capa)
    tache(lienzo, x, y)


def dibujar_sonrisa(lienzo: pygame.Surface, x: int, y: int) -> None:

    pygame.draw.arc(lienzo, (200, 40, 50), (x - 7, y - 6, 14, 10), 3.4, 6.0, 3)
    pygame.draw.rect(lienzo, (40, 20, 20), (x + 4, y + 1, 1, 1))              # el lunar
    tache(lienzo, x, y)


def dibujar_trofeo(lienzo: pygame.Surface, x: int, y: int, tiempo: float) -> None:

    capa = capa_vacia()
    dorado = (230, 180, 70)
    pygame.draw.rect(capa, dorado, (x - 4, y - 5, 8, 6))
    pygame.draw.circle(capa, dorado, (x - 5, y - 3), 2, 1)
    pygame.draw.circle(capa, dorado, (x + 5, y - 3), 2, 1)
    pygame.draw.rect(capa, dorado, (x - 1, y + 1, 2, 3))
    pygame.draw.rect(capa, (170, 120, 50), (x - 4, y + 4, 8, 2))
    pegar_con_contorno(lienzo, capa)

    # LOS DEDOS LARGOS DE ELLA AGARRANDO EL TROFEO
    for i in range(3):
        pygame.draw.line(lienzo, (226, 220, 214), (x - 3 + i * 3, y - 9), (x - 2 + i * 3, y - 4))

    if math.sin(tiempo * 4) > 0.5:
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            lienzo.set_at((x + 7 + dx, y - 6 + dy), (255, 250, 220))


def dibujar_globo(lienzo: pygame.Surface, cual: int, tiempo: float) -> None:

    quien, fx, fy = FANTASMAS[cual]
    boca = (fx - 2, fy + (46 if quien == "pequeno" else 22))
    x, y = GLOBOS[cual]

    detalles_ramas.burbuja(lienzo, pygame.Rect(x - 12, y - 10, 24, 20), boca)

    if cual == 0:
        dibujar_plato(lienzo, x, y)
    elif cual == 1:
        dibujar_sonrisa(lienzo, x, y)
    else:
        dibujar_trofeo(lienzo, x, y, tiempo)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 7

    lienzo = CAPAS["fijo"].copy()

    for quien, x, y in FANTASMAS:
        hueco_espejo.dibujar_fantasma(lienzo, quien, x, y, tiempo, 170)

    for cual in range(3):
        if fase > 0.6 + cual * 1.2:
            dibujar_globo(lienzo, cual, tiempo)

    # CORALINE LO REPITE PARA SI: UNA CHISPITA DE "ENTENDIDO" JUNTO A SU CABEZA
    if fase > 4.4:
        detalles_ramas.marca_sorpresa(lienzo, X_CORALINE + 2, Y_PISO - 94)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
