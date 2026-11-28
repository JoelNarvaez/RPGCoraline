"""FONDO DIBUJADO CON CODIGO: UNA JIRAFA (O UN SOMBRERO)... O ALGO CON OJOS DE BOTON.

La sala de las actrices (sala_ramas.py). Cada vecina lee la taza a su
manera, y cada una tiene su nube: la de la senorita Spink cambia entre una
jirafa y un sombrero (buena suerte); la de la senorita Forcible, palida,
muestra algo con muchas patas y dos ojos brillantes como botones. Se usa en
cap02_r21.

Lo que se mueve: la nube de Spink cambia de dibujo (cada 2 s), las patas del
bicho de Forcible se mueven y sus botones brillan; parpadeos.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import detalles_ramas
from interfaz.fondos import sala_ramas

NUBE_SPINK = pygame.Rect(574, 104, 56, 40)
NUBE_FORCIBLE = pygame.Rect(440, 74, 64, 46)

CAPAS = {}


def dibujar_jirafa(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.ellipse(capa, (236, 190, 90), (x - 9, y + 2, 16, 8))
    pygame.draw.line(capa, (236, 190, 90), (x + 4, y + 4), (x + 8, y - 10), 3)
    pygame.draw.rect(capa, (236, 190, 90), (x + 7, y - 13, 6, 4))
    for dx in (-7, -3, 2, 5):
        pygame.draw.line(capa, (236, 190, 90), (x + dx, y + 8), (x + dx, y + 13))
    pegar_con_contorno(lienzo, capa)
    for px, py in [(x - 5, y + 5), (x + 1, y + 4), (x + 6, y - 4)]:
        lienzo.set_at((px, py), (150, 100, 40))


def dibujar_sombrero(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.ellipse(capa, (90, 70, 120), (x - 14, y + 4, 28, 6))
    pygame.draw.rect(capa, (90, 70, 120), (x - 7, y - 8, 14, 14))
    pygame.draw.rect(capa, (220, 80, 110), (x - 7, y + 2, 14, 3))
    pegar_con_contorno(lienzo, capa)


def dibujar_bicho(lienzo: pygame.Surface, tiempo: float) -> None:

    """ALGO NEGRO CON MUCHAS PATAS QUE SE MUEVEN Y DOS OJOS DE BOTON QUE BRILLAN."""

    x, y = NUBE_FORCIBLE.centerx, NUBE_FORCIBLE.centery + 2
    for i in range(8):
        lado = -1 if i < 4 else 1
        k = i % 4
        mueve = int(math.sin(tiempo * 8 + i) * 2)
        pygame.draw.line(lienzo, (30, 26, 34), (x + lado * 4, y - 2 + k * 2), (x + lado * (14 + k), y - 6 + k * 5 + mueve))
    pygame.draw.ellipse(lienzo, (30, 26, 34), (x - 7, y - 7, 14, 12))

    brillo = (250, 250, 255) if math.sin(tiempo * 4) > 0 else (170, 170, 190)
    for dx in (-3, 3):
        pygame.draw.circle(lienzo, (10, 10, 14), (x + dx, y - 2), 2)
        lienzo.set_at((x + dx - 1, y - 3), brillo)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = sala_ramas.crear_sala("normal", "taza", True)

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    sala_ramas.ojos(lienzo, tiempo, "taza", True)

    detalles_ramas.nube(lienzo, NUBE_SPINK, (sala_ramas.X_SPINK + 2, 168))
    if int(tiempo / 2) % 2 == 0:
        dibujar_jirafa(lienzo, NUBE_SPINK.centerx, NUBE_SPINK.centery)
    else:
        dibujar_sombrero(lienzo, NUBE_SPINK.centerx, NUBE_SPINK.centery)

    detalles_ramas.nube(lienzo, NUBE_FORCIBLE, (sala_ramas.X_FORCIBLE - 4, 142), (220, 214, 226))
    dibujar_bicho(lienzo, tiempo)

    mostrar(ventana, lienzo)
