"""FONDO DIBUJADO CON CODIGO: DE REGRESO EN EL CAMION, MAS GRIS QUE SU ROPA NUEVA.

Adentro de un camion: los asientos verdes, el tubo para agarrarse y una
ventana larga con la ciudad gris pasando y gotas de lluvia. Coraline va
sentada junto a la ventana, mirando afuera, con una nubecita gris encima. La
mama, en el asiento de adelante, ni voltea: no le habla en todo el camino.
Se usa en cap03_r11.

Lo que se mueve: los edificios grises que pasan (dos capas a distinta
velocidad), las gotas que resbalan, el traqueteo del camion (todo brinca un
pixel) y la nubecita de Coraline.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, degradado, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import partes_ramas

Y_PISO = 300
VENTANA = pygame.Rect(404, 90, 236, 90)
X_CORALINE = 470
X_MAMA = 590

CAPAS = {}


def crear_interior() -> pygame.Surface:

    """EL INTERIOR DEL CAMION SIN LA VENTANA (ESA PARTE QUEDA TRANSPARENTE)."""

    interior = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    degradado(interior, pygame.Rect(0, 0, ANCHO, Y_PISO), (180, 186, 170), (150, 156, 140), 6)
    pygame.draw.rect(interior, (70, 74, 70), (0, Y_PISO, ANCHO, ALTO - Y_PISO))
    pygame.draw.rect(interior, (0, 0, 0, 0), VENTANA)
    pygame.draw.rect(interior, (110, 110, 104), VENTANA, 4)
    for x in range(VENTANA.x + 78, VENTANA.right, 78):
        pygame.draw.line(interior, (110, 110, 104), (x, VENTANA.y), (x, VENTANA.bottom), 4)
    pygame.draw.line(interior, (190, 190, 196), (0, 40), (ANCHO, 40), 3)

    partes_ramas.coraline_sentada(interior, X_CORALINE, Y_PISO - 30, False)
    personajes.dibujar_mama(interior, X_MAMA, Y_PISO + 40, False, 1)

    capa = capa_vacia()
    for x in (X_CORALINE - 30, X_MAMA - 40):
        pygame.draw.rect(capa, (70, 130, 100), (x, Y_PISO - 50, 70, 50), border_top_left_radius=8, border_top_right_radius=8)
        pygame.draw.rect(capa, (60, 110, 86), (x, Y_PISO - 30, 70, 30))
    pegar_con_contorno(interior, capa)

    return interior


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "interior" not in CAPAS:
        CAPAS["interior"] = crear_interior()

    tiempo = pygame.time.get_ticks() / 1000
    brinco = 1 if math.sin(tiempo * 9) > 0.7 else 0

    lienzo = pygame.Surface((ANCHO, ALTO))
    degradado(lienzo, VENTANA, (170, 176, 186), (140, 146, 156), 4)

    for capa_ciudad, velocidad, gris in [(0, 40, 120), (1, 90, 96)]:
        for i in range(8):
            ancho = 30 + (i * 17) % 20
            alto = 30 + (i * 23 + capa_ciudad * 11) % 50
            x = VENTANA.right - int((tiempo * velocidad + i * 60) % (VENTANA.width + 80))
            pygame.draw.rect(lienzo, (gris, gris, gris + 6), (x, VENTANA.bottom - alto, ancho, alto))

    for i in range(10):
        x = VENTANA.x + 6 + (i * 23) % (VENTANA.width - 12)
        y = VENTANA.y + int((tiempo * 20 + i * 9) % VENTANA.height)
        pygame.draw.line(lienzo, (210, 220, 236), (x, y), (x - 3, y + 3))

    lienzo.blit(CAPAS["interior"], (0, brinco))

    x, y = X_CORALINE, Y_PISO - 30 - 80
    capa = capa_vacia()
    for dx, r in [(-6, 5), (0, 7), (7, 5)]:
        pygame.draw.circle(capa, (120, 124, 140), (x + dx, y + int(math.sin(tiempo * 1.5) * 1.5)), r)
    pegar_con_contorno(lienzo, capa)

    partes_ramas.orillas(lienzo)

    mostrar(ventana, lienzo)
