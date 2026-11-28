"""FONDO DIBUJADO CON CODIGO: "LLORAR ESTA BIEN. LO QUE NO ESTA BIEN ES QUEDARSE LLORANDO".

El hueco de hueco_espejo.py visto de cerca (al doble). Coraline sentada, con
los ojos abiertos y una ultima lagrima. La nina de la cofia cuenta que al
principio lloraron mucho (a ella tambien le cae una lagrima palida), y del
nino de la capa sale una lucecita que llega al hombro de Coraline mientras
le dice que llorar esta bien. Se usa en cap07_r15.

Lo que se mueve: la lucecita que llega al hombro, la lagrima de la
nina, el globo que sale y se va, y la ultima lagrima de Coraline.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = hueco_espejo.Y_PISO
X_CORALINE = 504
OJO = (X_CORALINE + 7, Y_PISO - 48)
HOMBRO = (X_CORALINE + 4, Y_PISO - 40)
CAPA = (548, 186)
COFIA = (584, 196)
ACERCAMIENTO = (280, 135)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    hueco_espejo.dibujar_hueco(lienzo, 0.4)
    detalles_ramas.luz(lienzo, (CAPA[0], CAPA[1] + 34), 44, (190, 206, 246), 34)
    detalles_ramas.luz(lienzo, (COFIA[0], COFIA[1] + 34), 44, (190, 206, 246), 30)
    partes_ramas.coraline_sentada(lienzo, X_CORALINE, Y_PISO, False)

    return lienzo


def dibujar_luz_hombro(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA LUCECITA PALIDA SALE DEL NINO DE LA CAPA, FLOTA HASTA EL HOMBRO DE CORALINE Y SE QUEDA AHI."""

    avance = min(1.0, (tiempo % 8) / 2.5)
    inicio = (CAPA[0] - 6, CAPA[1] + 24)
    x = int(inicio[0] + (HOMBRO[0] - inicio[0]) * avance)
    y = int(inicio[1] + (HOMBRO[1] - inicio[1]) * avance)
    detalles_ramas.luz(lienzo, (x, y), 14, (210, 224, 255), 40)
    pygame.draw.circle(lienzo, hueco_espejo.COLOR_FANTASMA, (x, y), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    hueco_espejo.dibujar_fantasma(lienzo, "cofia", COFIA[0], COFIA[1], tiempo, 160)
    hueco_espejo.dibujar_fantasma(lienzo, "capa", CAPA[0], CAPA[1], tiempo, 180)
    dibujar_luz_hombro(lienzo, tiempo)

    # LA LAGRIMA PALIDA DE LA NINA (CAE MAS DESPACIO, COMO SI PESARA MENOS)
    flota = int(math.sin(tiempo * 1.4 + COFIA[0] * 0.05) * 3)
    partes_ramas.lagrimas(lienzo, COFIA[0] - 4, COFIA[1] + 17 + flota, tiempo * 0.6)

    if tiempo % 8 < 5:
        partes_ramas.lagrimas(lienzo, OJO[0], OJO[1], tiempo)

    if tiempo % 8 > 2.5:
        partes_ramas.globo_con_letras(lienzo, (548, 170), "LLORAR ESTÁ BIEN", (CAPA[0] - 2, CAPA[1] + 22))

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
