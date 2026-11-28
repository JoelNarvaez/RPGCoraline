"""FONDO DIBUJADO CON CODIGO: "UNO, DOS, TRES... NO, NO, OTRA VEZ".

La puerta cerrada del atico (puerta_atico.py). Del otro lado el anciano
ensaya con los ratones: los numeros salen por la rendija ("1", "2", "3"),
y luego un "NO NO" y vuelven a empezar. No quiere que lo interrumpan.
Coraline ya tiene otro plan: en su nube, una silla debajo de la llave negra.
Se usa en cap03_r14.

Lo que se mueve (ciclo de 6 s): los numeros que salen uno por uno, el
"NO NO" que tiembla, la nube de Coraline y las notas de la rendija.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import puerta_atico
from interfaz.fondos import detalles_ramas

PUERTA = puerta_atico.PUERTA
X_CORALINE = puerta_atico.X_CORALINE
Y_PISO = puerta_atico.Y_PISO
NUBE = pygame.Rect(420, 120, 58, 46)

CAPAS = {}


def dibujar_plan(lienzo: pygame.Surface) -> None:

    detalles_ramas.nube(lienzo, NUBE, (X_CORALINE + 2, Y_PISO - 90))
    x, y = NUBE.centerx, NUBE.centery
    capa = capa_vacia()
    pygame.draw.rect(capa, (130, 90, 60), (x - 8, y + 4, 14, 3))
    pygame.draw.line(capa, (110, 76, 52), (x - 7, y + 7), (x - 7, y + 14), 2)
    pygame.draw.line(capa, (110, 76, 52), (x + 5, y + 7), (x + 5, y + 14), 2)
    pygame.draw.line(capa, (110, 76, 52), (x + 5, y + 4), (x + 5, y - 6), 2)
    pegar_con_contorno(lienzo, capa)
    pygame.draw.circle(lienzo, (30, 26, 34), (x + 14, y - 12), 3, 1)
    pygame.draw.line(lienzo, (30, 26, 34), (x + 14, y - 9), (x + 14, y - 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = puerta_atico.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 6

    lienzo = CAPAS["fijo"].copy()
    puerta_atico.dibujar_gotas(lienzo, tiempo)
    puerta_atico.dibujar_rendija(lienzo, tiempo)

    for i, numero in enumerate(["1", "2", "3"]):
        if fase > 0.5 + i * 0.9 and fase < 4:
            detalles_ramas.letras(lienzo, numero, PUERTA.right + 6 + i * 12, PUERTA.y + 10 - i * 8, (250, 240, 210), 2)

    if 3.4 < fase < 5:
        temblor = int(math.sin(tiempo * 30))
        detalles_ramas.letras(lienzo, "NO NO", PUERTA.x + 6 + temblor, PUERTA.y - 16, (240, 120, 120), 2)

    dibujar_plan(lienzo)

    mostrar(ventana, lienzo)
