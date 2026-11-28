"""FONDO DIBUJADO CON CODIGO: SENTADA BAJO UN ARBOL DE PAPEL MIENTRAS EL MUNDO PIERDE COLOR.

El mundo gris de mundo_gris.py. Coraline se sienta bajo un arbol que parece
recortado en papel. En el cielo queda un ultimo pedacito azul que se va
encogiendo hasta desaparecer: ya ni el cielo se acuerda de ser azul. Junto a
ella, un relojito de arena: el tiempo corre en su contra. Se usa en
cap09_r05.

Lo que se mueve: el pedacito de cielo azul que se encoge y vuelve (ciclo de
8 s), el arbol que se dobla, la ceniza que cae y la arena del reloj.
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, degradado, capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import mundo_gris
from interfaz.fondos import partes_ramas

Y_PISO = mundo_gris.Y_PISO
X_CORALINE = 470
ARBOL = 506
CIELO_AZUL = (560, 70)
RELOJ = (X_CORALINE + 30, Y_PISO - 8)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_PISO), (150, 150, 154), (196, 196, 198), 10)
    degradado(lienzo, pygame.Rect(0, Y_PISO - 10, ANCHO, ALTO - Y_PISO + 10), (128, 128, 130), (96, 96, 100), 4)
    pygame.draw.rect(lienzo, (132, 130, 136), (300, 200, 90, Y_PISO - 200))
    pygame.draw.polygon(lienzo, (120, 118, 124), [(292, 202), (345, 168), (398, 202)])

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    partes_ramas.coraline_sentada(capa, X_CORALINE, Y_PISO, False)
    lienzo.blit(capa, (0, 0))

    lienzo = pygame.transform.grayscale(lienzo)
    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar_cielo_azul(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL ULTIMO PEDAZO DE CIELO AZUL: UNA NUBE DE COLOR QUE SE VA ENCOGIENDO HASTA DESAPARECER."""

    fase = (tiempo % 8) / 8
    radio = int(30 * (1 - fase))

    if radio < 2:
        return

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    for dx, k in [(-radio // 2, 0.7), (0, 1.0), (radio // 2, 0.7)]:
        pygame.draw.circle(capa, (120, 170, 230, 200), (CIELO_AZUL[0] + dx, CIELO_AZUL[1]), int(radio * k))
    lienzo.blit(capa, (0, 0))


def dibujar_reloj(lienzo: pygame.Surface, tiempo: float) -> None:

    """RELOJ DE ARENA GRIS A SU LADO; LA ARENA DE ARRIBA SE VA ACABANDO (EN 8 s)."""

    x, y = RELOJ
    queda = 1 - (tiempo % 8) / 8

    capa = capa_vacia()
    pygame.draw.rect(capa, (90, 90, 94), (x - 6, y - 18, 12, 2))
    pygame.draw.rect(capa, (90, 90, 94), (x - 6, y, 12, 2))
    pygame.draw.polygon(capa, (200, 200, 204), [(x - 4, y - 16), (x + 4, y - 16), (x, y - 8)])
    pygame.draw.polygon(capa, (200, 200, 204), [(x, y - 8), (x + 4, y), (x - 4, y)])
    pegar_con_contorno(lienzo, capa)

    arriba = int(queda * 6)
    if arriba > 0:
        pygame.draw.polygon(lienzo, (230, 200, 120), [(x - arriba // 2, y - 9 - arriba), (x + arriba // 2, y - 9 - arriba), (x, y - 9)])
    abajo = 6 - arriba
    if abajo > 0:
        pygame.draw.polygon(lienzo, (230, 200, 120), [(x, y - abajo), (x + abajo // 2 + 1, y - 1), (x - abajo // 2 - 1, y - 1)])
    if int(tiempo * 10) % 2 == 0:
        lienzo.set_at((x, y - 6), (240, 210, 140))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_cielo_azul(lienzo, tiempo)
    mundo_gris.dibujar_arbol_de_papel(lienzo, ARBOL, 150, 0.1, tiempo)
    mundo_gris.dibujar_arbol_de_papel(lienzo, 600, 120, 0.4, tiempo + 2)
    mundo_gris.dibujar_ceniza(lienzo, tiempo)
    dibujar_reloj(lienzo, tiempo)

    mostrar(ventana, lienzo)
