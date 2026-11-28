"""FONDO DIBUJADO CON CODIGO: CORALINE LES CUENTA DE SU CASA.

El hueco de hueco_espejo.py visto de cerca (al doble). Coraline les habla; en su nube aparece lo que cuenta: la casa rosa, el pozo del
prado y los perritos de las vecinas. Los tres fantasmas la escuchan como si
fuera el cuento mas bonito del mundo: brillan mas y les salen corazoncitos.
Se usa en cap07_r14.

Lo que se mueve: los perritos de la nube que
brincan, los corazoncitos palidos que suben y los fantasmas que flotan.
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
X_CORALINE = 500
HOMBRO = (X_CORALINE + 4, Y_PISO - 58)
FANTASMAS = [("pequeno", 466, 216), ("capa", 552, 186), ("cofia", 584, 194)]
NUBE = pygame.Rect(494, 128, 100, 54)
ACERCAMIENTO = (280, 135)

CAPAS = {}


def dibujar_casa(capa: pygame.Surface) -> None:

    """LA CASA ROSA, EL POZO Y EL PASTO, CHIQUITOS DENTRO DE LA NUBE."""

    x, y = NUBE.centerx - 30, NUBE.bottom - 14

    pygame.draw.rect(capa, (120, 170, 110), (x - 6, y, 72, 4))
    pygame.draw.rect(capa, (226, 150, 170), (x, y - 22, 26, 22))
    pygame.draw.polygon(capa, (110, 60, 80), [(x - 3, y - 22), (x + 13, y - 32), (x + 29, y - 22)])
    pygame.draw.rect(capa, (226, 150, 170), (x + 18, y - 34, 6, 10))                      # la torrecita
    pygame.draw.polygon(capa, (110, 60, 80), [(x + 16, y - 34), (x + 21, y - 40), (x + 26, y - 34)])
    for wx, wy in [(x + 4, y - 18), (x + 16, y - 18), (x + 4, y - 9)]:
        pygame.draw.rect(capa, (250, 230, 150), (wx, wy, 5, 5))
    pygame.draw.rect(capa, (100, 60, 60), (x + 16, y - 9, 6, 9))

    # EL POZO VIEJO EN EL PRADO
    pygame.draw.ellipse(capa, (130, 120, 120), (x + 40, y - 6, 16, 7))
    pygame.draw.ellipse(capa, (20, 16, 20), (x + 43, y - 5, 10, 4))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    hueco_espejo.dibujar_hueco(lienzo, 0.35)

    for quien, x, y in FANTASMAS:
        detalles_ramas.luz(lienzo, (x, y + 34), 46, (200, 214, 250), 44)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    detalles_ramas.nube(lienzo, NUBE, (X_CORALINE + 4, Y_PISO - 94))
    capa = capa_vacia()
    dibujar_casa(capa)
    pegar_con_contorno(lienzo, capa)

    return lienzo


def dibujar_perritos(lienzo: pygame.Surface, tiempo: float) -> None:

    """DOS PERRITOS NEGROS EN EL PRADO DE LA NUBE QUE BRINCAN POR TURNOS."""

    piso = NUBE.bottom - 14

    for i, x in enumerate([NUBE.centerx + 30, NUBE.centerx + 38]):
        brinco = int(max(0.0, math.sin(tiempo * 6 + i * 3)) * 3)
        y = piso - 4 - brinco
        pygame.draw.rect(lienzo, (24, 20, 28), (x - 3, y, 6, 3))
        pygame.draw.rect(lienzo, (24, 20, 28), (x + 2, y - 2, 3, 3))
        pygame.draw.line(lienzo, (24, 20, 28), (x - 3, y), (x - 5, y - 2))
        pygame.draw.line(lienzo, (24, 20, 28), (x - 2, y + 3), (x - 2, y + 4))
        pygame.draw.line(lienzo, (24, 20, 28), (x + 2, y + 3), (x + 2, y + 4))


def dibujar_corazones(lienzo: pygame.Surface, tiempo: float) -> None:

    for i in range(len(FANTASMAS)):

        quien, x, y = FANTASMAS[i]
        fase = (tiempo * 0.4 + i * 0.33) % 1
        alfa = int(230 * (1 - fase))

        capa = pygame.Surface((8, 7), pygame.SRCALPHA)
        detalles_ramas.corazon(capa, 0, 0, (236, 200, 230, alfa))
        lienzo.blit(capa, (x - 4 + int(math.sin(fase * 7) * 3), y - 4 - int(fase * 22)))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    for quien, x, y in FANTASMAS:
        hueco_espejo.dibujar_fantasma(lienzo, quien, x - 2, y, tiempo, 190)

    dibujar_perritos(lienzo, tiempo)
    dibujar_corazones(lienzo, tiempo)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
