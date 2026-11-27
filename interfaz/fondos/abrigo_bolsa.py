"""FONDO DIBUJADO CON CODIGO: NADIE SE VA DE VIAJE SIN SU BOLSA.

El pasillo de la casa de verdad (el de espejo_pasillo.py, sin el espejo)
al anochecer, con la puerta del armario abierta. En el perchero sigue
colgado el abrigo cafe del papa y, en una silla, la bolsa roja de la mama.
Coraline los mira con un signo de pregunta: busco en cada cuarto y esto es
lo unico que encontro. Se usa en cap05_r17.

Lo que se mueve: el abrigo se mece un poquito, un brillo pasa por el broche
de la bolsa y el "?" de Coraline aparece y desaparece.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mezclar, brillo, orillas_oscuras, mostrar
from interfaz.fondos import espejo_pasillo
from interfaz.fondos import sala_actrices
from interfaz.fondos import detalles_ramas

Y_PISO = espejo_pasillo.Y_PISO
X_CORALINE = 470
PERCHERO = 540
SILLA = 596
BROCHE = (SILLA + 2, Y_PISO - 62)

ABRIGO = (120, 80, 56)
ABRIGO_SOMBRA = (90, 58, 42)
BOLSA = (170, 40, 50)

CAPAS = {}


def dibujar_perchero(capa: pygame.Surface) -> None:

    """PERCHERO DE PIE CON SUS GANCHOS."""

    pygame.draw.line(capa, (80, 56, 40), (PERCHERO, 90), (PERCHERO, Y_PISO - 4), 4)
    pygame.draw.line(capa, (80, 56, 40), (PERCHERO - 16, Y_PISO), (PERCHERO + 16, Y_PISO), 4)
    pygame.draw.circle(capa, (110, 80, 56), (PERCHERO, 88), 5)
    for dx in (-10, 10):
        pygame.draw.line(capa, (80, 56, 40), (PERCHERO, 100), (PERCHERO + dx, 94), 2)


def dibujar_abrigo(capa: pygame.Surface, mece: int) -> None:

    """EL ABRIGO LARGO DEL PAPA, COLGADO DE UN GANCHO, CON BOTONES Y BOLSILLOS."""

    x = PERCHERO + 10 + mece
    forma = [(x - 10, 98), (x + 10, 98), (x + 22, 200), (x - 20, 200)]
    pygame.draw.polygon(capa, ABRIGO, forma)
    pygame.draw.polygon(capa, ABRIGO_SOMBRA, [(x + 4, 104), (x + 10, 98), (x + 22, 200), (x + 8, 200)])
    pygame.draw.polygon(capa, (150, 110, 80), [(x - 8, 98), (x, 112), (x + 8, 98)])
    for y in (126, 146, 166):
        pygame.draw.circle(capa, (60, 40, 30), (x, y), 2)
    pygame.draw.rect(capa, ABRIGO_SOMBRA, (x - 16, 176, 10, 3))
    pygame.draw.rect(capa, ABRIGO_SOMBRA, (x + 6, 176, 10, 3))


def dibujar_silla(capa: pygame.Surface) -> None:

    """SILLA DE MADERA CON LA BOLSA ROJA DE LA MAMA ENCIMA (ASA Y BROCHE DORADO)."""

    pygame.draw.rect(capa, (120, 76, 48), (SILLA - 16, Y_PISO - 40, 34, 5))
    pygame.draw.rect(capa, (120, 76, 48), (SILLA + 14, Y_PISO - 90, 4, 52))
    pygame.draw.rect(capa, (120, 76, 48), (SILLA + 14, Y_PISO - 90, 4, 4))
    for x in (SILLA - 14, SILLA + 14):
        pygame.draw.line(capa, (96, 60, 40), (x, Y_PISO - 36), (x, Y_PISO), 3)

    pygame.draw.arc(capa, mezclar(BOLSA, (0, 0, 0), 0.3), (SILLA - 10, Y_PISO - 74, 22, 24), 0.2, 2.9, 3)
    pygame.draw.rect(capa, BOLSA, (SILLA - 13, Y_PISO - 62, 28, 22), border_radius=4)
    pygame.draw.rect(capa, mezclar(BOLSA, (0, 0, 0), 0.25), (SILLA - 13, Y_PISO - 62, 28, 6), border_radius=3)
    pygame.draw.rect(capa, (230, 190, 80), (BROCHE[0] - 2, BROCHE[1] + 2, 5, 4))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    espejo_pasillo.dibujar_pasillo(lienzo)

    capa = capa_vacia()
    dibujar_perchero(capa)
    dibujar_silla(capa)
    pegar_con_contorno(lienzo, capa)

    sala_actrices.dibujar_coraline(lienzo, X_CORALINE, True)

    detalles_ramas.oscurecer(lienzo, (20, 24, 60, 90))
    brillo(lienzo, espejo_pasillo.PUERTA_COCINA.center, 90, (210, 214, 200), 40)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    capa = capa_vacia()
    dibujar_abrigo(capa, int(math.sin(tiempo * 1.2) * 2))
    pegar_con_contorno(lienzo, capa)

    if (tiempo * 0.5) % 1 < 0.2:
        detalles_ramas.luz(lienzo, BROCHE, 10, (255, 240, 180), 90)
        pygame.draw.line(lienzo, (255, 250, 220), (BROCHE[0] - 4, BROCHE[1] + 4), (BROCHE[0] + 5, BROCHE[1] + 4))

    if tiempo % 4 < 2.8:
        rect = pygame.Rect(X_CORALINE + 6, Y_PISO - 136, 22, 24)
        detalles_ramas.burbuja(lienzo, rect, (X_CORALINE + 6, Y_PISO - 96))
        detalles_ramas.letras(lienzo, "?", rect.x + 5, rect.y + 5, detalles_ramas.COLOR_TINTA, 3)

    mostrar(ventana, lienzo)
