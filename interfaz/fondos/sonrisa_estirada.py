"""FONDO DIBUJADO CON CODIGO: UNA SONRISA QUE SE ESTIRA MAS DE LO QUE DEBERIA.

La entrada del otro departamento (despedida_otros.py), muy de cerca (al
doble) en la cara de la otra madre. Su sonrisa roja se estira y se estira,
mas de lo que una sonrisa deberia poder, casi hasta las orejas, mientras
dice "PIENSALO". Tenemos todo el tiempo del mundo. Se usa en cap03_r27.

Lo que se mueve (ciclo de 6 s): la sonrisa que se estira y regresa, los
botones que brillan y el globo.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import despedida_otros
from interfaz.fondos import partes_ramas

X_MADRE = despedida_otros.X_MADRE
BOCA = (X_MADRE, 155)
ACERCAMIENTO = (330, 86)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    despedida_otros.dibujar_entrada(lienzo)
    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "normal")
    pegar_con_contorno(lienzo, capa)
    brillo(lienzo, despedida_otros.PUERTA.center, 100, (240, 250, 220), 60)

    return lienzo


def dibujar_sonrisa(lienzo: pygame.Surface, tiempo: float) -> None:

    """TAPA LA BOCA DE SIEMPRE CON PIEL Y DIBUJA UNA SONRISA ROJA QUE SE ESTIRA."""

    fase = (tiempo % 6) / 6
    estira = math.sin(fase * math.pi)
    ancho = 4 + int(estira * 9)

    piel = lienzo.get_at((BOCA[0] + 2, BOCA[1] - 5))
    pygame.draw.rect(lienzo, piel, (BOCA[0] - 5, BOCA[1] - 2, 10, 4))
    pygame.draw.arc(lienzo, (200, 30, 40), (BOCA[0] - ancho, BOCA[1] - 7, ancho * 2, 8 + int(estira * 6)), 3.3, 6.1, 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)
    dibujar_sonrisa(lienzo, tiempo)

    if tiempo % 6 > 2:
        partes_ramas.globo_con_letras(lienzo, (X_MADRE + 30, 118), "PIÉNSALO", (X_MADRE + 6, 154), False)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
