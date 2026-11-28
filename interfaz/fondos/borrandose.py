"""FONDO DIBUJADO CON CODIGO: LOS FANTASMAS SE VAN BORRANDO.

El hueco de hueco_espejo.py visto de cerca (al doble). La nina de la cofia
explica que, si nadie encuentra sus almas, se van borrando: "PRIMERO EL
NOMBRE...". El mas pequeno ya casi no se ve: se le desprenden pedacitos de
luz que suben y se apagan. Coraline lo mira con tristeza. Se usa en
cap07_r13.

Lo que se mueve: el pequeno se apaga y se vuelve a prender, cada vez menos;
sus pedacitos suben; los otros dos tambien sueltan algunos, mas despacio.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = hueco_espejo.Y_PISO
X_CORALINE = 504
FANTASMAS = [("pequeno", 466, 216), ("cofia", 552, 194), ("capa", 584, 186)]
ACERCAMIENTO = (280, 135)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    hueco_espejo.dibujar_hueco(lienzo, 0.3)

    for quien, x, y in FANTASMAS[1:]:
        detalles_ramas.luz(lienzo, (x, y + 34), 40, (190, 206, 246), 26)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    return lienzo


def dibujar_pedacitos(lienzo: pygame.Surface, centro: tuple, tiempo: float, cuantos: int, rapido: float) -> None:

    """PEDACITOS DE LUZ QUE SE DESPRENDEN DE UN FANTASMA, SUBEN EN ZIGZAG Y SE APAGAN."""

    for i in range(cuantos):

        fase = (tiempo * rapido + i / cuantos) % 1
        x = centro[0] + ((i * 13) % 17) - 8 + int(math.sin(fase * 8 + i) * 3)
        y = centro[1] + ((i * 7) % 20) - int(fase * 40)
        alfa = int(220 * (1 - fase))

        capa = pygame.Surface((2, 2), pygame.SRCALPHA)
        capa.fill((226, 234, 248, alfa))
        lienzo.blit(capa, (x, y))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    # EL PEQUENO: CASI NADA, Y DE VEZ EN CUANDO DESAPARECE DEL TODO UN MOMENTO
    pequeno = 30 + int((math.sin(tiempo * 0.8) + 1) * 30)
    if tiempo % 5 > 4.4:
        pequeno = 8

    quien, x, y = FANTASMAS[0]
    hueco_espejo.dibujar_fantasma(lienzo, quien, x, y, tiempo, pequeno)
    dibujar_pedacitos(lienzo, (x, y + 50), tiempo, 10, 0.5)

    for quien, x, y in FANTASMAS[1:]:
        hueco_espejo.dibujar_fantasma(lienzo, quien, x, y, tiempo, 130)
        dibujar_pedacitos(lienzo, (x, y + 30), tiempo + x, 3, 0.25)

    if tiempo % 6 > 1:
        partes_ramas.globo_con_letras(lienzo, (548, 172), "PRIMERO EL NOMBRE...", (FANTASMAS[1][1] - 2, FANTASMAS[1][2] + 22))

    if tiempo % 3 < 2.2:
        partes_ramas.lagrimas(lienzo, X_CORALINE + 8, Y_PISO - 66, tiempo)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
