"""FONDO DIBUJADO CON CODIGO: A LOS TREINTA PASOS, LA PIEDRA SE VUELVE ALFOMBRA.

Adentro del pasillo de piedra, visto hacia el fondo (las paredes de
pasillo_oscuro.py, de cerca). Coraline guardo la piedra y camina contando con
los ojos cerrados: los numeros salen uno por uno ("28", "29", "30"). Al
llegar a treinta, el piso de piedra se va cubriendo de una alfombra roja con
dibujos, y del fondo llega olor a comida y una luz calida de cocina. Se usa
en cap03_r19.

Lo que se mueve (ciclo de 8 s): los numeros, la alfombra que avanza por el
piso, la luz que se calienta y los rizos de olor.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mezclar, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

FUGA = (520, 150)             # el punto del fondo del pasillo
X_CORALINE = 520
Y_PISO = 330

CAPAS = {}


def crear_pasillo() -> pygame.Surface:

    """PAREDES, TECHO Y PISO DE PIEDRA QUE SE JUNTAN EN EL PUNTO DEL FONDO."""

    lienzo = pygame.Surface((ANCHO, ALTO))
    lienzo.fill((10, 10, 14))
    for i in range(12):
        k = 1 - i / 12
        rect = pygame.Rect(0, 0, int(640 * k) + 8, int(360 * k) + 6)
        rect.center = (int(FUGA[0] + (320 - FUGA[0]) * k), int(FUGA[1] + (180 - FUGA[1]) * k))
        color = mezclar((10, 10, 14), (70, 66, 70), k)
        pygame.draw.rect(lienzo, color, rect, 3)
    for i in range(60):
        x = (i * 53) % ANCHO
        y = (i * 37) % ALTO
        if abs(x - FUGA[0]) > 40 or abs(y - FUGA[1]) > 30:
            pygame.draw.rect(lienzo, (60, 56, 62), (x, y, 6, 3))

    return lienzo


def dibujar_alfombra(lienzo: pygame.Surface, avance: float) -> None:

    """LA ALFOMBRA ROJA QUE SE EXTIENDE POR EL PISO DESDE EL FONDO HACIA CORALINE."""

    if avance <= 0:
        return

    y_fin = int(FUGA[1] + (ALTO - FUGA[1]) * avance)
    for y in range(FUGA[1] + 4, y_fin):
        k = (y - FUGA[1]) / (ALTO - FUGA[1])
        mitad = int(4 + k * 180)
        color = (150, 40, 50) if (y // 6) % 2 else (170, 60, 64)
        pygame.draw.line(lienzo, color, (FUGA[0] - mitad, y), (FUGA[0] + mitad, y))
        if (y // 6) % 4 == 0:
            pygame.draw.line(lienzo, (230, 180, 80), (FUGA[0] - mitad // 2, y), (FUGA[0] + mitad // 2, y))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "pasillo" not in CAPAS:
        CAPAS["pasillo"] = crear_pasillo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 8

    lienzo = CAPAS["pasillo"].copy()

    calor = min(1.0, max(0.0, (fase - 3) / 3))
    detalles_ramas.luz(lienzo, FUGA, 60, (255, 200, 120), int(10 + calor * 70))
    dibujar_alfombra(lienzo, calor)

    paso = int(abs(math.sin(tiempo * 4)) * 2)
    lienzo.blit(personajes.sprite_coraline_ojos_cerrados(True), (X_CORALINE - 19, Y_PISO - 92 - paso))

    for i, numero in enumerate(["28", "29", "30"]):
        if fase > 0.5 + i * 0.9:
            detalles_ramas.letras(lienzo, numero, X_CORALINE + 24 + i * 16, Y_PISO - 110 - i * 6, (240, 236, 220), 2)

    if calor > 0.3:
        for i in range(3):
            sube = (tiempo * 0.4 + i / 3) % 1
            x = FUGA[0] - 10 + i * 10 + int(math.sin(sube * 8 + i) * 4)
            y = int(FUGA[1] + (Y_PISO - 80 - FUGA[1]) * sube)
            pygame.draw.circle(lienzo, (250, 210, 150), (x, y), 1 + int(sube * 2))

    partes_ramas.orillas(lienzo)

    mostrar(ventana, lienzo)
