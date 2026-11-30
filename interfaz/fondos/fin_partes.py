"""PARTES COMPARTIDAS POR LOS FONDOS DE LOS FINALES (fin_*.py)."""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mezclar
from interfaz.fondos import detalles_ramas

COLORES_FIESTA = [(240, 90, 110), (250, 200, 70), (110, 190, 240), (140, 220, 140), (220, 140, 240)]


def nota_musical(lienzo: pygame.Surface, x: int, y: int, color: tuple, doble: bool = False) -> None:

    """UNA NOTITA: BOLITA, PALITO Y BANDERITA (O DOS NOTAS UNIDAS)."""

    pygame.draw.circle(lienzo, color, (x, y), 2)
    pygame.draw.line(lienzo, color, (x + 2, y), (x + 2, y - 8))
    if doble:
        pygame.draw.circle(lienzo, color, (x + 7, y + 1), 2)
        pygame.draw.line(lienzo, color, (x + 9, y + 1), (x + 9, y - 7))
        pygame.draw.line(lienzo, color, (x + 2, y - 8), (x + 9, y - 7), 2)
    else:
        pygame.draw.line(lienzo, color, (x + 2, y - 8), (x + 5, y - 5))


def notas_flotando(lienzo: pygame.Surface, tiempo: float, origen: tuple, destino: tuple, cuantas: int,
                   velocidad: float = 0.12) -> None:

    """NOTITAS DE COLORES QUE VIAJAN DE origen A destino MECIENDOSE Y SE APAGAN AL LLEGAR."""

    for k in range(cuantas):
        fase = (tiempo * velocidad + k / cuantas) % 1
        x = int(origen[0] + (destino[0] - origen[0]) * fase + math.sin(tiempo * 2 + k * 1.7) * 8)
        y = int(origen[1] + (destino[1] - origen[1]) * fase + math.cos(tiempo * 1.5 + k) * 4)
        color = mezclar(COLORES_FIESTA[k % len(COLORES_FIESTA)], (20, 20, 40), fase * 0.8)
        nota_musical(lienzo, x, y, color, k % 3 == 0)


def motas(lienzo: pygame.Surface, tiempo: float, rect: pygame.Rect, color: tuple, cuantas: int,
          velocidad: float = 4.0) -> None:

    """POLVO DE LUZ QUE SUBE DESPACIO Y BRILLA DE A RATOS."""

    for k in range(cuantas):
        x = rect.x + (k * 53 + int(math.sin(tiempo * 0.7 + k) * 6)) % rect.width
        y = rect.bottom - int((tiempo * velocidad + k * 37) % rect.height)
        if math.sin(tiempo * 3 + k * 2.1) > -0.2:
            lienzo.set_at((x, y), color)
            if math.sin(tiempo * 3 + k * 2.1) > 0.8:
                lienzo.set_at((x + 1, y), color)
                lienzo.set_at((x, y - 1), color)


def confeti(lienzo: pygame.Surface, tiempo: float, rect: pygame.Rect, cuantos: int) -> None:

    """PAPELITOS DE COLORES QUE CAEN GIRANDO (SE VEN MAS ANCHOS O MAS DELGADOS AL GIRAR)."""

    for k in range(cuantos):
        fase = (tiempo * (0.15 + (k % 5) * 0.03) + k * 0.173) % 1
        x = rect.x + int((k * 61 + math.sin(tiempo * 2 + k) * 10) % rect.width)
        y = rect.y + int(fase * rect.height)
        ancho = 1 + int(abs(math.sin(tiempo * 6 + k)) * 2)
        pygame.draw.rect(lienzo, COLORES_FIESTA[k % len(COLORES_FIESTA)], (x, y, ancho, 2))


def titilar(lienzo: pygame.Surface, tiempo: float, rect: pygame.Rect, cuantas: int,
            color: tuple = (255, 255, 240)) -> None:

    """ESTRELLITAS QUE PRENDEN Y APAGAN EN rect."""

    for k in range(cuantas):
        if math.sin(tiempo * (1.5 + k % 3) + k * 2.3) > 0.3:
            x = rect.x + (k * 37) % rect.width
            y = rect.y + (k * 23) % rect.height
            lienzo.set_at((x, y), color)
            if math.sin(tiempo * 2 + k) > 0.85:
                for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    lienzo.set_at((x + dx, y + dy), mezclar(color, (0, 0, 0), 0.4))


def corazones(lienzo: pygame.Surface, tiempo: float, x: int, y: int, color: tuple, cuantos: int = 3) -> None:

    """CORAZONCITOS QUE SUBEN DESDE (x, y) MECIENDOSE."""

    for k in range(cuantos):
        fase = (tiempo * 0.3 + k / cuantos) % 1
        cx = x + int(math.sin(tiempo * 2 + k * 2) * 8)
        cy = y - int(fase * 40)
        if fase < 0.85:
            detalles_ramas.corazon(lienzo, cx, cy, mezclar(color, (255, 255, 255), fase * 0.5))


def cono_de_luz(lienzo: pygame.Surface, punta: tuple, centro_base: tuple, ancho_base: int, color: tuple,
                alfa: int) -> None:

    """UN HAZ DE LUZ TRANSPARENTE QUE SALE DE punta Y SE ABRE HASTA centro_base."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    puntos = [punta, (centro_base[0] - ancho_base // 2, centro_base[1]), (centro_base[0] + ancho_base // 2, centro_base[1])]
    pygame.draw.polygon(capa, (color[0], color[1], color[2], max(0, min(255, alfa))), puntos)
    lienzo.blit(capa, (0, 0))


def velo(lienzo: pygame.Surface, color: tuple) -> None:

    """TINE TODO EL LIENZO CON UN COLOR TRANSPARENTE (r, g, b, alfa)."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    capa.fill(color)
    lienzo.blit(capa, (0, 0))
