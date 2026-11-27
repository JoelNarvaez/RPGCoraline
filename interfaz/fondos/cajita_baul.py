"""FONDO DIBUJADO CON CODIGO: UNA CAJITA EN EL FONDO DEL BAUL.

Desde los ojos de Coraline, el baul de juguetes del otro cuarto
(otro_cuarto.py) de cerca y visto por la piedra (como en armario_piedra.py).
Afuera del agujero, los juguetes tienen sus colores de siempre. Por la
piedra estan quietos y polvosos, grises... menos una cajita en el fondo del
baul, cerrada con un candadito diminuto, que parece mirarla.
Se usa en cap06_r08.

Lo que se mueve: el polvo que flota dentro del agujero, el candadito que
destella y la mano que tiembla un poco.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import otro_cuarto
from interfaz.fondos import armario_piedra

ZONA = pygame.Rect(242, 160, ANCHO // 2, ALTO // 2)
BAUL = otro_cuarto.BAUL
CAJITA = ((BAUL.centerx - ZONA.x) * 2 + 4, (BAUL.y - ZONA.y) * 2 + 16)
CENTRO = (CAJITA[0], CAJITA[1] - 4)
RADIO = 54


def crear_cerca() -> pygame.Surface:

    """EL BAUL Y EL TAPETE DEL OTRO CUARTO, AGRANDADOS AL DOBLE."""

    cuarto = pygame.Surface((ANCHO, ALTO))
    otro_cuarto.dibujar_cuarto(cuarto, True)

    return pygame.transform.scale(cuarto.subsurface(ZONA), (ANCHO, ALTO))


def dibujar_cajita(verdad: pygame.Surface) -> None:

    """EN LA VISTA DE VERDAD: LA CAJITA CON SU CANDADITO, LO UNICO QUE NO ESTA GRIS."""

    x, y = CAJITA
    pygame.draw.rect(verdad, (30, 24, 30), (x - 15, y - 9, 30, 20))
    pygame.draw.rect(verdad, (130, 70, 90), (x - 14, y - 8, 28, 18))
    pygame.draw.rect(verdad, (100, 50, 70), (x - 14, y - 8, 28, 5))
    pygame.draw.arc(verdad, (200, 170, 80), (x - 4, y - 6, 8, 8), 0, 3.14, 2)
    pygame.draw.rect(verdad, (220, 190, 90), (x - 4, y - 2, 8, 6))
    verdad.set_at((x, y), (40, 30, 20))

    # POLVO SOBRE LOS JUGUETES GRISES
    for i in range(30):
        px = x - 50 + (i * 37) % 100
        py = y - 40 + (i * 23) % 60
        verdad.set_at((px, py), (200, 200, 210))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "baul" not in armario_piedra.CAPAS:
        armario_piedra.preparar_capas(crear_cerca(), "baul")
        dibujar_cajita(armario_piedra.CAPAS["baul"][1])

    tiempo = pygame.time.get_ticks() / 1000

    temblor = (int(math.sin(tiempo * 8) * 1), int(math.cos(tiempo * 6) * 1))
    centro = (CENTRO[0] + temblor[0], CENTRO[1] + temblor[1])

    lienzo = armario_piedra.componer_vista("baul", centro, RADIO)

    # EL CANDADITO DESTELLA, COMO SI LA MIRARA
    if (tiempo * 0.6) % 1 < 0.2:
        x, y = CAJITA
        pygame.draw.line(lienzo, (255, 250, 210), (x - 6, y), (x + 6, y))
        pygame.draw.line(lienzo, (255, 250, 210), (x, y - 6), (x, y + 6))

    armario_piedra.dibujar_mano_bata(lienzo, centro, RADIO)

    mostrar(ventana, lienzo)
