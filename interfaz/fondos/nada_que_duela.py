"""FONDO DIBUJADO CON CODIGO: "COSITAS. NADA QUE DUELA. BUENO, CASI NADA".

La entrada del otro departamento (despedida_otros.py). A Coraline se le
enfria la mejilla (escarchita). En su globo: una aguja
con hilo negro y dos botones (las "cositas"). Despues los dos se rien al
mismo tiempo, igualito ("JA" de los dos, en el mismo instante). Se usa en
cap03_r26.

Lo que se mueve (ciclo de 6 s): el globo con la aguja que brilla, la
escarcha en la mejilla, y la risa sincronizada de los dos.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import despedida_otros
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import cocina_ramas
from interfaz.fondos import detalles_otros

X_MADRE = detalles_otros.X_MADRE
X_PADRE = detalles_otros.X_PADRE
X_CORALINE = detalles_otros.X_CORALINE
Y_PISO = detalles_otros.Y_PISO
MEJILLA = (X_CORALINE + 10, Y_PISO - 64)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    despedida_otros.dibujar_entrada(lienzo)
    capa = capa_vacia()
    personajes.dibujar_otro_padre(capa, X_PADRE, "normal")
    personajes.dibujar_otra_madre(capa, X_MADRE, "normal")
    pegar_con_contorno(lienzo, capa)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar_aguja(lienzo: pygame.Surface, x: int, y: int) -> None:

    pygame.draw.line(lienzo, (190, 190, 200), (x - 8, y + 6), (x + 2, y - 6), 1)
    pygame.draw.circle(lienzo, (190, 190, 200), (x + 3, y - 7), 1)
    pygame.draw.lines(lienzo, (20, 20, 24), False, [(x + 3, y - 7), (x + 6, y - 2), (x + 4, y + 3), (x + 8, y + 6)])
    for dx in (-2, 9):
        pygame.draw.circle(lienzo, (20, 16, 20), (x + dx, y + 1), 3)
        lienzo.set_at((x + dx - 1, y), (150, 150, 160))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 6

    lienzo = CAPAS["fijo"].copy()
    personajes.dibujar_botones(lienzo, personajes.ojos_otro_padre(X_PADRE), tiempo, True)
    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)
    partes_ramas.chispas(lienzo, MEJILLA, 6, tiempo, (220, 240, 255), 5)

    if fase < 3.5:
        cocina_ramas.globo_dibujo(lienzo, (500, 100), 22, 18, dibujar_aguja, (X_MADRE, 158))
    else:
        brinco = int(abs(math.sin(tiempo * 6)) * 3)
        for x, y in [(X_MADRE - 20, 126), (X_PADRE - 20, 112)]:
            detalles_ramas.letras(lienzo, "JA JA", x, y - brinco, (240, 140, 170), 2)

    mostrar(ventana, lienzo)
