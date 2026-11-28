"""FONDO DIBUJADO CON CODIGO: "BUSCA DONDE CRECEN LAS FLORES"... Y SON DE PAPEL.

Afuera de la casa torcida (jardin_torcido.py). Coraline busca entre las
flores del jardin: son recortes de papel que se doblan tiesos y enseñan la
orilla blanca; debajo solo hay mas papel. Coraline no entiende ("?") y
detras, la otra madre se rie con los brazos cruzados ("JA JA"). Se usa en
cap09_r01.

Lo que se mueve: la casa ondula, las flores se doblan de golpe, pedacitos de
papel vuelan, la risa brinca y los botones brillan.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import partes_ramas
from interfaz.fondos import jardin_torcido

X_CORALINE = jardin_torcido.X_CORALINE
X_MADRE = jardin_torcido.X_MADRE
Y_PISO = jardin_torcido.Y_PISO

CAPAS = {}


def dibujar_papelitos(lienzo: pygame.Surface, tiempo: float) -> None:

    """PEDACITOS DE PAPEL BLANCO QUE SALEN DE ENTRE LAS FLORES Y VUELAN DANDO VUELTAS."""

    for i in range(5):
        fase = (tiempo * 0.35 + i / 5) % 1
        x = X_CORALINE + 20 + i * 9 + int(math.sin(fase * 8 + i) * 8)
        y = Y_PISO - 10 - int(fase * 70)
        ancho = 3 if int(tiempo * 6 + i) % 2 else 1
        pygame.draw.rect(lienzo, (246, 244, 236), (x, y, ancho, 3))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "figuras" not in CAPAS:
        CAPAS["figuras"] = jardin_torcido.figuras("brazos_cruzados")

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = pygame.Surface((ANCHO, ALTO))
    jardin_torcido.casa_ondulada(lienzo, tiempo)
    lienzo.blit(CAPAS["figuras"], (0, 0))
    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)

    jardin_torcido.flores_de_papel(lienzo, tiempo, 410, ANCHO, Y_PISO + 8)
    dibujar_papelitos(lienzo, tiempo)

    # LA RISA DE LA OTRA MADRE Y LA DUDA DE CORALINE (LETRAS AL REVES: LA ESCENA ESTA VOLTEADA)
    for i in range(2):
        brinco = int(abs(math.sin(tiempo * 6 + i)) * 4)
        partes_ramas.letras_al_reves(lienzo, "JA", X_MADRE - 34 + i * 26, 100 - i * 10 - brinco, (240, 120, 160), 2)

    if tiempo % 3 < 2:
        partes_ramas.letras_al_reves(lienzo, "?", X_CORALINE + 2, Y_PISO - 110, (250, 240, 220), 2)

    mostrar(ventana, lienzo)
