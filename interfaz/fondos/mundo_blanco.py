"""PARTES COMPARTIDAS: LAS RAMAS DEL FIN DEL MUNDO (CAPITULO 6).

Todas son la misma tarde gris de fin_del_mundo.py (cielo, pasto, arboles que
se borran y la blancura) y la casa rosa vista desde atras, pero con otras
composiciones. Los nodos que las usan tienen "espejo": true y el diseño
exploracion_derecha, igual que cap06_n02: aqui se dibuja la accion a la
derecha y en el juego queda a la izquierda. Por eso estas escenas no llevan
letras (saldrian al reves).

- dibujar_fondo(): cielo y pasto de punta a punta.
- dibujar_casa(): la casa rosa completa y chiquita, vista desde atras.
- blancura(): la nada blanca que tapa el mundo desde una orilla.

Lo de fin_del_mundo.py no cambio.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mezclar, degradado
from interfaz.fondos import fin_del_mundo

Y_PISO = fin_del_mundo.Y_PISO
COLOR_BLANCO = fin_del_mundo.COLOR_BLANCO
COLOR_CASA = fin_del_mundo.COLOR_CASA


def dibujar_fondo(lienzo: pygame.Surface) -> None:

    """CIELO DE DIA MEDIO GRIS Y PASTO CON FLORECITAS EN TODO EL ANCHO."""

    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_PISO), (150, 176, 206), (214, 222, 226), 12)
    degradado(lienzo, pygame.Rect(0, Y_PISO - 14, ANCHO, ALTO - Y_PISO + 14), fin_del_mundo.COLOR_PASTO, (62, 100, 60), 5)

    for i in range(110):
        x = (i * 37) % ANCHO
        y = Y_PISO - 10 + (i * 13) % 60
        pygame.draw.line(lienzo, (120, 170, 100), (x, y), (x + 1, y - 3))

        if i % 7 == 0:
            pygame.draw.rect(lienzo, [(240, 220, 90), (236, 130, 160), (250, 250, 240)][i % 3], (x + 3, y - 2, 2, 2))


def dibujar_casa(capa: pygame.Surface, x: int, ancho: int) -> pygame.Rect:

    """LA CASA ROSA VISTA DESDE ATRAS, COMPLETA Y CHIQUITA. x ES SU ORILLA IZQUIERDA. REGRESA SU RECTANGULO."""

    alto = ancho * 3 // 4
    casa = pygame.Rect(x, Y_PISO - alto, ancho, alto)

    pygame.draw.rect(capa, COLOR_CASA, casa)
    pygame.draw.rect(capa, mezclar(COLOR_CASA, (0, 0, 0), 0.2), (casa.right - ancho // 8, casa.y, ancho // 8, alto))
    pygame.draw.polygon(capa, (120, 60, 56), [(casa.x - 8, casa.y + 2), (casa.centerx, casa.y - alto // 2),
                                              (casa.right + 8, casa.y + 2)])

    # TORRECITA, PUERTA DE ATRAS Y VENTANAS
    pygame.draw.rect(capa, COLOR_CASA, (casa.x + 6, casa.y - alto // 2, ancho // 6, alto // 2 + 4))
    pygame.draw.polygon(capa, (120, 60, 56), [(casa.x + 2, casa.y - alto // 2), (casa.x + 6 + ancho // 12, casa.y - alto),
                                              (casa.x + 10 + ancho // 6, casa.y - alto // 2)])
    pygame.draw.rect(capa, (150, 60, 90), (casa.centerx - 6, casa.bottom - 26, 12, 26))
    for vx in (casa.x + ancho // 5, casa.right - ancho // 3):
        pygame.draw.rect(capa, (100, 90, 110), (vx, casa.y + 12, 12, 14))
        pygame.draw.line(capa, (210, 220, 230), (vx + 6, casa.y + 12), (vx + 6, casa.y + 25))

    return casa


def blancura(lienzo: pygame.Surface, desde: int, hacia_derecha: bool, largo: int = 150) -> None:

    """TAPA EL MUNDO CON BLANCO A PARTIR DE desde, CADA VEZ MAS FUERTE HACIA LA ORILLA."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)

    rango = range(desde, ANCHO) if hacia_derecha else range(desde, -1, -1)

    for x in rango:
        avance = min(abs(x - desde) / largo, 1)
        pygame.draw.line(capa, (*COLOR_BLANCO, int(255 * avance ** 0.8)), (x, 0), (x, ALTO))

    lienzo.blit(capa, (0, 0))


def respiro(lienzo: pygame.Surface, desde: int, tiempo: float) -> None:

    """LA ORILLA DE LA BLANCURA AVANZA Y SE RETIRA UN POQUITO, COMO SI RESPIRARA."""

    capa = pygame.Surface((80, ALTO), pygame.SRCALPHA)

    for x in range(80):
        pygame.draw.line(capa, (*COLOR_BLANCO, int(math.sin(x / 80 * math.pi) * 40)), (x, 0), (x, ALTO))

    lienzo.blit(capa, (desde - 20 - int((math.sin(tiempo * 0.8) + 1) * 14), 0))
