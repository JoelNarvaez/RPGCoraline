"""FONDO DIBUJADO CON CODIGO: EL REFRIGERADOR LLENO DE ESCARABAJOS.

Desde los ojos de Coraline, como en vista_piedra.py: el refrigerador de la
otra cocina, abierto, al doble. Sin la piedra solo hay pasteles (de fresa,
de chocolate y una gelatina). Por el agujero, las repisas estan llenas de
escarabajos negros que se mueven despacio. Se usa en cap08_r12.

Lo que se mueve: la piedra pasa de repisa en repisa (2.5 s en cada una) y,
por el agujero, los escarabajos caminan y mueven las patas.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import otra_cocina
from interfaz.fondos import cocina_ramas

ZONA = pygame.Rect(320, 120, ANCHO // 2, ALTO // 2)
REFRI = cocina_ramas.REFRI

CAPAS = {}


def en_pantalla(x: float, y: float) -> tuple:

    return (int((x - ZONA.x) * 2), int((y - ZONA.y) * 2))


PUNTOS = [en_pantalla(REFRI.centerx - 4, REFRI.y + 32), en_pantalla(REFRI.centerx - 4, REFRI.y + 72),
          en_pantalla(REFRI.centerx - 4, REFRI.y + 108)]


def cocina_bonita(lienzo: pygame.Surface) -> None:

    otra_cocina.dibujar_cocina(lienzo)
    cocina_ramas.dibujar_refri(lienzo, True)


def cocina_de_verdad(lienzo: pygame.Surface) -> None:

    """EL REFRI SIN PASTELES: REPISAS OXIDADAS Y MANCHADAS (LOS ESCARABAJOS VAN APARTE)."""

    otra_cocina.dibujar_cocina(lienzo)
    cocina_ramas.dibujar_refri(lienzo, False)
    adentro = REFRI.inflate(-6, -6)
    pygame.draw.rect(lienzo, (120, 110, 96), adentro)
    for y in (REFRI.y + 40, REFRI.y + 80, REFRI.y + 116):
        pygame.draw.line(lienzo, (80, 60, 50), (adentro.x, y), (adentro.right, y))
    cocina_ramas.telaranas_y_polvo(lienzo, adentro)


def dibujar_escarabajos(verdad: pygame.Surface, tiempo: float) -> None:

    """ESCARABAJOS NEGROS CON BRILLO VERDOSO QUE CAMINAN DE IDA Y VUELTA EN CADA REPISA (YA AGRANDADOS)."""

    adentro = REFRI.inflate(-6, -6)

    for i in range(12):

        repisa = REFRI.y + 40 + (i % 3) * 38
        ida = math.sin(tiempo * (0.6 + (i % 4) * 0.15) + i * 1.7)
        x = adentro.x + 4 + int((ida + 1) / 2 * (adentro.width - 8))
        y = repisa - 3 - (i // 3) * 6

        px, py = en_pantalla(x, y)
        mira = 1 if math.cos(tiempo * (0.6 + (i % 4) * 0.15) + i * 1.7) > 0 else -1

        pygame.draw.ellipse(verdad, (20, 20, 24), (px - 6, py - 4, 12, 8))
        pygame.draw.line(verdad, (60, 70, 60), (px, py - 4), (px, py + 3))
        pygame.draw.circle(verdad, (20, 20, 24), (px + mira * 6, py), 2)

        paso = int(tiempo * 10 + i) % 2
        for dx in (-3, 0, 3):
            pygame.draw.line(verdad, (20, 20, 24), (px + dx, py + 3), (px + dx + (1 if paso else -1), py + 6))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "afuera" not in CAPAS:
        CAPAS.update(cocina_ramas.preparar_vista(ZONA, cocina_bonita, cocina_de_verdad))

    tiempo = pygame.time.get_ticks() / 1000
    centro = cocina_ramas.recorrido(PUNTOS, tiempo, 2.5)

    verdad = CAPAS["verdad"].copy()
    dibujar_escarabajos(verdad, tiempo)

    lienzo = cocina_ramas.pegar_vista(CAPAS, centro, verdad)

    mostrar(ventana, lienzo)
