"""FONDO DIBUJADO CON CODIGO: "ALGUIEN QUE VIVIO AQUI HACE MUCHO, MUCHO TIEMPO".

El salon con la puerta abierta a los ladrillos (ladrillos_partes.py). La
mama cuenta lo que oyo a las vecinas: en su nube, como foto vieja (en
sepia), la casa de antes con una silueta alta y delgada en la ventana,
de dedos muy largos. Luego cambia de tema: la nube se vuelve una olla del
papa echando humo (hoy cocina el). Se usa en cap01_r23.

Lo que se mueve (ciclo de 8 s): la nube sepia que tiembla como foto vieja, la
silueta que aparece y se borra en la ventana, despues la olla con humo.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import salon_puerta
from interfaz.fondos import detalles_ramas
from interfaz.fondos import ladrillos_partes

NUBE = pygame.Rect(470, 74, 84, 56)
SEPIA_OSCURO = (90, 70, 56)
SEPIA = (170, 140, 110)
SEPIA_CLARO = (220, 196, 160)

CAPAS = {}


def dibujar_recuerdo(lienzo: pygame.Surface, tiempo: float) -> None:

    detalles_ramas.nube(lienzo, NUBE, ladrillos_partes.BOCA_MAMA, SEPIA_CLARO)
    x, y = NUBE.centerx, NUBE.centery + 4
    pygame.draw.rect(lienzo, SEPIA, (x - 18, y - 10, 36, 22))
    pygame.draw.polygon(lienzo, SEPIA_OSCURO, [(x - 21, y - 10), (x, y - 22), (x + 21, y - 10)])
    ventana = pygame.Rect(x - 5, y - 6, 10, 12)
    pygame.draw.rect(lienzo, SEPIA_CLARO, ventana)

    # LA SILUETA EN LA VENTANA: CABEZA, CUELLO LARGO Y DEDOS QUE SE ASOMAN
    alfa = int(max(0.0, math.sin(tiempo * 0.9)) * 255)
    if alfa > 30:
        capa = pygame.Surface((10, 12), pygame.SRCALPHA)
        pygame.draw.circle(capa, (*SEPIA_OSCURO, alfa), (5, 3), 3)
        pygame.draw.rect(capa, (*SEPIA_OSCURO, alfa), (3, 6, 4, 6))
        for i in range(3):
            pygame.draw.line(capa, (*SEPIA_OSCURO, alfa), (1 + i * 3, 8), (1 + i * 3, 11))
        lienzo.blit(capa, ventana.topleft)

    # TIEMBLA COMO FOTO VIEJA: RAYITAS QUE APARECEN
    for i in range(2):
        rx = NUBE.x + 16 + int((tiempo * 37 + i * 29) % (NUBE.width - 32))
        pygame.draw.line(lienzo, SEPIA_CLARO, (rx, y - 12), (rx, y + 10))


def dibujar_olla(lienzo: pygame.Surface, tiempo: float) -> None:

    detalles_ramas.nube(lienzo, NUBE, ladrillos_partes.BOCA_MAMA)
    x, y = NUBE.centerx, NUBE.centery + 6
    capa = capa_vacia()
    pygame.draw.rect(capa, (140, 140, 150), (x - 10, y - 4, 20, 10))
    pygame.draw.line(capa, (100, 100, 110), (x - 14, y - 3), (x - 10, y - 3), 2)
    pegar_con_contorno(lienzo, capa)
    for i in range(3):
        fase = (tiempo * 0.8 + i / 3) % 1
        pygame.draw.circle(lienzo, (70, 70, 76), (x - 4 + i * 4, y - 8 - int(fase * 14)), 2 + int(fase * 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = ladrillos_partes.crear_salon()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    salon_puerta.dibujar_polvo(lienzo, tiempo)

    if tiempo % 8 < 5:
        dibujar_recuerdo(lienzo, tiempo)
    else:
        dibujar_olla(lienzo, tiempo)

    mostrar(ventana, lienzo)
