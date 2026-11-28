"""FONDO DIBUJADO CON CODIGO: HASTA LA TIERRA ES DE MENTIRAS.

Afuera de la casa torcida (jardin_torcido.py), de cerca (al doble).
Coraline, de rodillas junto a las flores de papel, escarbo un hueco:
salen mas recortes de papel y, al fondo, solo hay un hueco blanco, como el
fin del mundo. Se usa en cap09_r07.

Lo que se mueve: los papelitos que salen volando del
hueco, el blanco del fondo que "respira" un poco y las flores que se doblan.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import partes_ramas
from interfaz.fondos import jardin_torcido

Y_PISO = jardin_torcido.Y_PISO
X_CORALINE = 524
HUECO = pygame.Rect(546, Y_PISO - 4, 40, 12)
ACERCAMIENTO = (300, 150)

CAPAS = {}


def crear_figuras() -> pygame.Surface:

    """CORALINE DE RODILLAS (SENTADA SOBRE LAS PIERNAS), VIENDO EL HUECO."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    partes_ramas.coraline_sentada(capa, X_CORALINE, Y_PISO, False)

    return capa


def crear_orilla_hueco() -> pygame.Surface:

    """LA ORILLA DE TIERRA (PAPEL CAFE) DEL HUECO, CON SU CONTORNO. SE ARMA UNA VEZ."""

    capa = capa_vacia()
    pygame.draw.ellipse(capa, (150, 110, 80), HUECO.inflate(10, 6))
    orilla = capa_vacia()
    pegar_con_contorno(orilla, capa)

    return orilla


def dibujar_hueco(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL HUECO: ORILLA DE TIERRA DE PAPEL CAFE Y, ADENTRO, BLANCO QUE LATE UN POCO."""

    if "orilla" not in CAPAS:
        CAPAS["orilla"] = crear_orilla_hueco()

    lienzo.blit(CAPAS["orilla"], (0, 0))

    blanco = 236 + int(math.sin(tiempo * 1.5) * 8)
    pygame.draw.ellipse(lienzo, (blanco, blanco, blanco + 4 if blanco < 251 else 255), HUECO)

    # LOS RECORTES DE PAPEL AMONTONADOS EN LA ORILLA
    for i in range(6):
        x = HUECO.x - 6 + i * 9
        pygame.draw.rect(lienzo, (240, 236, 226), (x, HUECO.bottom - 1 + (i % 2), 5, 2))


def dibujar_papelitos(lienzo: pygame.Surface, tiempo: float) -> None:

    for i in range(6):
        fase = (tiempo * 0.6 + i / 6) % 1
        x = HUECO.centerx + int(math.cos(i * 1.7) * fase * 40)
        y = HUECO.y - int(math.sin(fase * math.pi) * 34)
        ancho = 3 if int(tiempo * 8 + i) % 2 else 1
        pygame.draw.rect(lienzo, (246, 244, 236), (x, y, ancho, 3))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "figuras" not in CAPAS:
        CAPAS["figuras"] = crear_figuras()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = pygame.Surface((ANCHO, ALTO))
    jardin_torcido.casa_ondulada(lienzo, tiempo)
    jardin_torcido.flores_de_papel(lienzo, tiempo, 430, HUECO.x - 8, Y_PISO + 6)
    jardin_torcido.flores_de_papel(lienzo, tiempo + 3, HUECO.right + 12, ANCHO, Y_PISO + 6)
    lienzo.blit(CAPAS["figuras"], (0, 0))
    dibujar_hueco(lienzo, tiempo)
    dibujar_papelitos(lienzo, tiempo)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
