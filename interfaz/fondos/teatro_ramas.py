"""PARTES COMPARTIDAS: LAS RAMAS DEL TEATRO DE LAS VECINAS (CAPITULO 4).

Todas usan el teatro de teatro_vecinas.py (pared, arco, cortinas, tarima y
butacas) y a los personajes de personajes.py. Aqui solo esta lo que se
repite entre ellas:

- PERROS_ATRAS / PERROS_DELANTE: donde se sientan los perros (los mismos
  lugares que en teatro_vecinas).
- dibujar_perros(): los perros, cada uno a su tiempo o todos a la vez (como
  un solo perro), con ojos rojos o amarillos si hace falta.
- dibujar_ojos_perros(): solo los ojos, para cuando la sala esta a oscuras.
- coraline_en_butaca(): Coraline sentada en una butaca de la fila de
  adelante (se ve de la cintura para arriba, detras del respaldo).
- dibujar_bolsita(): la bolsita de chocolates, en cualquier lugar.

Lo de teatro_vecinas.py y teatro_funcion.py no cambio.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos import personajes

Y_ESCENARIO = 240                   # donde pisan las actrices
Y_FILA_ATRAS = 300
Y_FILA_DELANTE = 350

PERROS_ATRAS = [95, 205, 315, 535]
PERROS_DELANTE = [85, 195, 305, 555]


def salto_perro(tiempo: float, desfase: float) -> int:

    """LO MISMO QUE BRINCA UN PERRO EN personajes.dibujar_perro (PARA SABER DONDE QUEDAN SUS OJOS)."""

    return int(abs(math.sin((tiempo + desfase) * 4)) * 3)


def lugares_perros(tiempo: float, juntos: bool) -> list:

    """(x DE LA COLA, y DEL PISO, desfase) DE CADA PERRO."""

    lugares = []

    for i, x in enumerate(PERROS_ATRAS):
        lugares.append((x, Y_FILA_ATRAS, 0 if juntos else i * 0.8))

    for i, x in enumerate(PERROS_DELANTE):
        lugares.append((x, Y_FILA_DELANTE, 0 if juntos else i * 0.9 + 1))

    return lugares


def dibujar_perros(lienzo: pygame.Surface, tiempo: float, juntos: bool, color_ojos: tuple = None) -> None:

    """TODOS LOS PERROS DEL PUBLICO. juntos: BRINCAN AL MISMO TIEMPO. color_ojos: OJOS QUE BRILLAN."""

    for x, y, desfase in lugares_perros(tiempo, juntos):

        personajes.dibujar_perro(lienzo, x, y, tiempo, desfase)

        if color_ojos is not None:
            y_ojo = y - salto_perro(tiempo, desfase) - 20
            pygame.draw.rect(lienzo, color_ojos, (x - 36, y_ojo, 3, 2))


def dibujar_ojos_perros(lienzo: pygame.Surface, tiempo: float, color: tuple, volteados: bool) -> None:

    """SOLO LOS OJITOS DE LOS PERROS (PARA LA SALA A OSCURAS). volteados: MIRAN A LA DERECHA."""

    for i, (x, y, desfase) in enumerate(lugares_perros(0, False)):

        if (tiempo + i * 0.9) % 5 < 0.15:
            continue                                    # parpadea

        y_ojo = y - salto_perro(0, desfase) - 20
        x_ojo = (ANCHO - 1 - (x - 35)) - 2 if volteados else x - 36

        pygame.draw.rect(lienzo, color, (x_ojo, y_ojo, 3, 2))


def perro_hacia_derecha(lienzo: pygame.Surface, x_cola: int, y_piso: int, tiempo: float, desfase: float) -> None:

    """UN PERRO DE personajes.py VOLTEADO PARA QUE MIRE A LA DERECHA. x_cola ES DONDE QUEDA SU COLA."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    personajes.dibujar_perro(capa, ANCHO - 1 - x_cola, y_piso, tiempo, desfase)
    lienzo.blit(pygame.transform.flip(capa, True, False), (0, 0))


def respaldo(lienzo: pygame.Surface, x: int) -> None:

    """EL RESPALDO DE UNA BUTACA DE LA FILA DE ADELANTE (x ES SU ORILLA IZQUIERDA)."""

    pygame.draw.rect(lienzo, (40, 22, 35), (x, 315, 59, 42), border_radius=5)
    pygame.draw.rect(lienzo, (91, 34, 50), (x + 4, 319, 51, 34), border_radius=4)
    pygame.draw.line(lienzo, (140, 64, 72), (x + 8, 323), (x + 50, 323), 2)


def coraline_en_butaca(lienzo: pygame.Surface, x_butaca: int) -> int:

    """CORALINE SENTADA EN LA BUTACA QUE EMPIEZA EN x_butaca. REGRESA EL CENTRO DE CORALINE."""

    x = x_butaca + 29
    personajes.dibujar_coraline_chica(lienzo, x, Y_FILA_DELANTE + 6, True)
    respaldo(lienzo, x_butaca)

    return x


def dibujar_bolsita(lienzo: pygame.Surface, x: int, y: int) -> None:

    """BOLSITA DE PAPEL ABIERTA CON CHOCOLATES REDONDOS. (x, y) ES LA ESQUINA DE ARRIBA."""

    pygame.draw.polygon(lienzo, (105, 57, 39), [(x, y), (x + 20, y), (x + 18, y + 16), (x + 2, y + 16)])
    pygame.draw.polygon(lienzo, (165, 105, 65), [(x + 3, y + 2), (x + 17, y + 2), (x + 15, y + 13), (x + 5, y + 13)])

    for dx in (4, 9, 14):
        pygame.draw.circle(lienzo, (70, 36, 28), (x + dx, y), 3)
        pygame.draw.rect(lienzo, (150, 96, 70), (x + dx - 1, y - 2, 1, 1))


def ambiente(lienzo: pygame.Surface, color: tuple) -> None:

    """UNA CAPA DE COLOR SOBRE TODA LA SALA (color LLEVA SU ALFA)."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    capa.fill(color)
    lienzo.blit(capa, (0, 0))
