"""FONDO DIBUJADO CON CODIGO: LA MARCA EN LA PALMA. YA ES DE MANANA.

Muy de cerca, sobre la colcha de parches de Coraline (bolsillos_vacios.py),
con la luz clara de la manana que entra por la ventana. La mano de Coraline
se abre despacio: durmio con la llave apretada en el puno y en la palma le
quedo marcada, rojita, la forma de la llave con sus dientes. La llave negra
descansa junto a la mano, con su cordel. Se usa en cap12_r10.

Lo que se mueve: los dedos que se abren y se estiran, la marca que late un
poquito, el destello de la llave y las motitas en el rayo de sol.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, mezclar, brillo, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import bolsillos_vacios
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

PALMA = (526, 226)
LLAVE = (470, 300)
PIEL = personajes.PIEL_CHIBI
PIEL_SOMBRA = personajes.PIEL_CHIBI_SOMBRA
MARCA = (214, 120, 120)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    bolsillos_vacios.dibujar_colcha(lienzo)

    # LUZ CLARA DE MANANA
    capa = pygame.Surface((ANCHO, ALTO))
    capa.fill((40, 38, 30))
    lienzo.blit(capa, (0, 0), special_flags=pygame.BLEND_ADD)
    rayo = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(rayo, (255, 246, 210, 46), [(380, 0), (520, 0), (640, 260), (500, 360), (420, 360)])
    lienzo.blit(rayo, (0, 0))
    brillo(lienzo, (500, 60), 160, (255, 244, 210), 50)

    return lienzo


def dibujar_mano(lienzo: pygame.Surface, abierta: float) -> None:

    """LA MANO ABIERTA VISTA DE FRENTE, CON LA MANGA DE LA PIJAMA ENTRANDO DESDE ABAJO."""

    x, y = PALMA

    # MANGA DE LA PIJAMA
    pygame.draw.rect(lienzo, COLOR_CONTORNO, (x - 34, y + 40, 70, ALTO - y - 38))
    pygame.draw.rect(lienzo, (170, 190, 220), (x - 33, y + 42, 68, ALTO - y - 40))
    for yy in range(y + 50, ALTO, 10):
        pygame.draw.line(lienzo, (240, 240, 250), (x - 33, yy), (x + 34, yy), 2)

    # DEDOS (SE ESTIRAN SEGUN abierta) Y PULGAR
    for i in range(4):
        base = (x - 28 + i * 19, y - 30)
        largo = 30 + int(abierta * 26) - abs(i - 1.5) * 6
        punta = (base[0] + (i - 1.5) * 4 * abierta, base[1] - largo)
        pygame.draw.line(lienzo, COLOR_CONTORNO, base, punta, 20)
        pygame.draw.line(lienzo, PIEL, base, punta, 18)
        pygame.draw.circle(lienzo, COLOR_CONTORNO, (int(punta[0]), int(punta[1])), 10)
        pygame.draw.circle(lienzo, PIEL, (int(punta[0]), int(punta[1])), 9)
        pygame.draw.line(lienzo, PIEL_SOMBRA, (base[0] - 4, base[1] - 10), (base[0] + 4, base[1] - 10))

    pygame.draw.line(lienzo, COLOR_CONTORNO, (x - 40, y + 6), (x - 66, y - 18 + int((1 - abierta) * 16)), 18)
    pygame.draw.line(lienzo, PIEL, (x - 40, y + 6), (x - 66, y - 18 + int((1 - abierta) * 16)), 16)

    # LA PALMA
    pygame.draw.ellipse(lienzo, COLOR_CONTORNO, (x - 46, y - 44, 92, 92))
    pygame.draw.ellipse(lienzo, PIEL, (x - 44, y - 42, 88, 88))
    pygame.draw.line(lienzo, PIEL_SOMBRA, (x - 30, y + 26), (x - 8, y + 34), 2)
    pygame.draw.line(lienzo, PIEL_SOMBRA, (x - 36, y - 26), (x + 30, y - 22), 2)


def dibujar_marca(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA FORMA DE LA LLAVE MARCADA EN LA PALMA: EL ARO, EL TUBO Y LOS DIENTES."""

    x, y = PALMA
    color = mezclar(MARCA, PIEL, (math.sin(tiempo * 2) + 1) * 0.15)
    pygame.draw.circle(lienzo, color, (x - 22, y - 2), 9, 3)
    pygame.draw.line(lienzo, color, (x - 13, y - 2), (x + 26, y - 2), 4)
    for dx, alto in [(14, 10), (22, 7)]:
        pygame.draw.rect(lienzo, color, (x + dx, y, 4, alto))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    bolsillos_vacios.dibujar_llave(lienzo, LLAVE, tiempo)

    abierta = min(1.0, (tiempo % 6) / 2.0)
    dibujar_mano(lienzo, abierta)
    dibujar_marca(lienzo, tiempo)

    for k in range(12):
        avance = (tiempo * 0.05 + k / 12) % 1
        lienzo.set_at((int(420 + avance * 200 + math.sin(tiempo + k) * 6), int(avance * 300 + (k * 13) % 40)), (255, 246, 210))

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
