"""PARTES DEL JARDIN TORCIDO PARA LAS RAMAS DEL CAPITULO 9.

Las ramas de cap09_n01 (r01, r06, r07 y r08) pasan afuera de la casa
torcida de casa_torcida.py. Aqui esta lo que se repite:

- casa_ondulada(): la casa medio gris que ondula (la de casa_torcida.py).
- flores_de_papel(): un macizo de flores recortadas en papel que se doblan
  tiesas, como hojas, y enseñan la orilla blanca.
- figuras(): la otra madre (en la pose que se pida) y Coraline, con su
  contorno, en una capa aparte que no ondula.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mezclar
from interfaz.fondos import personajes
from interfaz.fondos import casa_torcida

X_CORALINE = casa_torcida.X_CORALINE
X_MADRE = casa_torcida.X_MADRE
Y_PISO = 300

COLORES_FLOR = [(230, 120, 150), (240, 200, 90), (150, 130, 220), (240, 150, 100)]


def casa_ondulada(lienzo: pygame.Surface, tiempo: float) -> None:

    if "casa" not in casa_torcida.CAPAS:
        casa_torcida.crear_capas()

    lienzo.fill((40, 30, 50))
    casa_torcida.dibujar_casa_ondulada(lienzo, tiempo)
    lienzo.blit(casa_torcida.CAPAS["orillas"], (0, 0))


def figuras(pose_madre: str, con_coraline: bool = True) -> pygame.Surface:

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, pose_madre)
    figuras = capa_vacia()
    pegar_con_contorno(figuras, capa)

    if con_coraline:
        personajes.dibujar_coraline_chica(figuras, X_CORALINE, Y_PISO, True)

    return figuras


def flores_de_papel(lienzo: pygame.Surface, tiempo: float, desde: int, hasta: int, y: int) -> None:

    """FLORES DE PAPEL EN FILA: TALLO RECTO, CUATRO PETALOS PLANOS Y UNA ORILLA BLANCA QUE SE VE
    CUANDO SE DOBLAN. NO SE MECEN SUAVE COMO LAS DE VERDAD: SE DOBLAN DE GOLPE."""

    capa = capa_vacia()
    orillas = []

    for i, x in enumerate(range(desde, hasta, 14)):

        alto = 18 + (i * 7) % 10
        doblez = 1 if math.sin(tiempo * 1.1 + i * 1.9) > 0.4 else 0
        cabeza = (x + doblez * 3, y - alto)
        color = COLORES_FLOR[i % len(COLORES_FLOR)]

        pygame.draw.line(capa, (110, 150, 100), (x, y), cabeza, 2)
        pygame.draw.polygon(capa, (120, 170, 110), [(x, y - 6), (x - 6, y - 10), (x - 1, y - 9)])     # hoja recortada

        ancho = 3 if doblez else 6
        for dx, dy in [(-ancho, 0), (ancho, 0), (0, -5), (0, 4)]:
            pygame.draw.rect(capa, color, (cabeza[0] + dx - 2, cabeza[1] + dy - 2, 5, 5))
        pygame.draw.rect(capa, mezclar(color, (60, 40, 30), 0.5), (cabeza[0] - 1, cabeza[1] - 1, 3, 3))

        if doblez:
            orillas.append(cabeza)

    # TODAS LAS FLORES SE PEGAN JUNTAS (EL CONTORNO ES LENTO) Y LUEGO LAS ORILLAS BLANCAS DEL PAPEL
    pegar_con_contorno(lienzo, capa)

    for cabeza in orillas:
        pygame.draw.line(lienzo, (250, 250, 246), (cabeza[0] + 4, cabeza[1] - 4), (cabeza[0] + 4, cabeza[1] + 4))
