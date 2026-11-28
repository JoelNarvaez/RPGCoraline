"""FONDO DIBUJADO CON CODIGO: "DIJE DONDE BUSCAR. NO DONDE ENCONTRAR".

Afuera de la casa torcida (jardin_torcido.py), con las flores de papel al
frente. Coraline le reclama la trampa (venita de enojo). La otra madre se
explica con dos dibujos en su globo: una lupa con una palomita (buscar) y un
cofre con una X (encontrar). Se usa en cap09_r06.

Lo que se mueve: la casa ondula, el globo cambia de la lupa al cofre (ciclo
de 6 s), la venita de Coraline late y las flores se doblan.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import cocina_ramas
from interfaz.fondos import jardin_torcido

X_CORALINE = jardin_torcido.X_CORALINE
X_MADRE = jardin_torcido.X_MADRE
Y_PISO = jardin_torcido.Y_PISO
GLOBO = (520, 104)
BOCA = (X_MADRE - 2, 158)

CAPAS = {}


def dibujar_lupa(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.circle(capa, (200, 220, 240), (x - 3, y - 2), 5)
    pygame.draw.circle(capa, (120, 90, 60), (x - 3, y - 2), 5, 1)
    pygame.draw.line(capa, (120, 90, 60), (x + 1, y + 2), (x + 5, y + 6), 2)
    pegar_con_contorno(lienzo, capa)
    pygame.draw.lines(lienzo, (60, 170, 80), False, [(x + 3, y - 6), (x + 5, y - 4), (x + 9, y - 9)], 2)


def dibujar_cofre(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.rect(capa, (150, 100, 50), (x - 7, y - 3, 14, 9))
    pygame.draw.rect(capa, (180, 130, 60), (x - 7, y - 7, 14, 5), border_top_left_radius=3, border_top_right_radius=3)
    pygame.draw.rect(capa, (240, 200, 80), (x - 1, y - 2, 2, 3))
    pegar_con_contorno(lienzo, capa)
    pygame.draw.line(lienzo, detalles_ramas.COLOR_ENOJO, (x - 8, y - 8), (x + 8, y + 7), 2)
    pygame.draw.line(lienzo, detalles_ramas.COLOR_ENOJO, (x + 8, y - 8), (x - 8, y + 7), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "figuras" not in CAPAS:
        CAPAS["figuras"] = jardin_torcido.figuras("normal")

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = pygame.Surface((ANCHO, ALTO))
    jardin_torcido.casa_ondulada(lienzo, tiempo)
    lienzo.blit(CAPAS["figuras"], (0, 0))
    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)
    jardin_torcido.flores_de_papel(lienzo, tiempo, 410, ANCHO, Y_PISO + 8)

    if tiempo % 6 < 3:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 22, 20, dibujar_lupa, BOCA)
    else:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 22, 20, dibujar_cofre, BOCA)

    if math.sin(tiempo * 4) > -0.3:
        detalles_ramas.marca_enojo(lienzo, X_CORALINE - 6, Y_PISO - 96)

    mostrar(ventana, lienzo)
