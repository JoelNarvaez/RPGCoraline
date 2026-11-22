"""FONDO DIBUJADO CON CODIGO: EL POZO TAPADO CON TABLAS, AL ATARDECER.

Ya se oyo el golpe lejano en el fondo del pozo. Coraline lo tapo con unas
tablas viejas, para que nadie caiga ahi ni nada pueda salir, y regresa a casa
justo a tiempo para la cena. El cielo esta naranja y morado, en la casa rosa
de verdad (la de regreso_niebla.py) ya hay luces prendidas y salen
luciernagas del pasto. Del pozo sale, de vez en cuando, un ecito: "pum".
Se usa en cap13_n04 y en su rama cap13_r04.

Lo que se mueve: Coraline caminando hacia la casa, las luciernagas, el pasto,
las ventanas tibias y el eco del pozo.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, degradado, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import regreso_niebla
from interfaz.fondos import jardin_pozo

Y_PISO = regreso_niebla.Y_PISO
POZO = (396, Y_PISO + 4)
X_CORALINE = 462
VENTANAS = [(544, 120, 18, 26), (604, 120, 18, 26), (534, 226, 16, 36)]

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    jardin_pozo.dibujar_cielo(lienzo, "atardecer")

    # ARBOLES OSCUROS A LO LEJOS
    for x, r in [(40, 40), (110, 30), (200, 46), (290, 34)]:
        pygame.draw.circle(lienzo, (50, 40, 60), (x, Y_PISO - 30), r)
    pygame.draw.rect(lienzo, (50, 40, 60), (0, Y_PISO - 30, 330, 30))

    # LA CASA SE PONE DEL COLOR DEL ATARDECER (MAS OSCURA Y MORADA)
    casa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    regreso_niebla.dibujar_casa(casa)
    casa.fill((170, 130, 170, 255), special_flags=pygame.BLEND_RGBA_MULT)
    lienzo.blit(casa, (0, 0))
    for rect in VENTANAS:
        regreso_niebla.ventana_blanca(lienzo, rect, True)
        brillo(lienzo, (rect[0] + rect[2] // 2, rect[1] + rect[3] // 2), 26, (255, 200, 120), 50)

    # EL PASTO
    degradado(lienzo, pygame.Rect(0, Y_PISO - 6, ANCHO, ALTO - Y_PISO + 6), (80, 86, 64), (34, 36, 40), 6)
    for k in range(80):
        x = (k * 41) % ANCHO
        y = Y_PISO + (k * 17) % (ALTO - Y_PISO)
        pygame.draw.line(lienzo, (60, 70, 50), (x, y), (x + 1, y - 4))

    # UN CAMINITO DE TIERRA HACIA LA PUERTA
    pygame.draw.polygon(lienzo, (110, 90, 80), [(420, ALTO), (470, ALTO), (586, Y_PISO), (570, Y_PISO)])

    jardin_pozo.dibujar_pozo(lienzo, POZO, 70, "tablas")
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_coraline(lienzo: pygame.Surface, tiempo: float) -> None:

    """CORALINE CAMINANDO HACIA LA CASA, CON PASITOS (SUBE Y BAJA UN PIXEL)."""

    paso = abs(int(math.sin(tiempo * 5) * 2))
    x = X_CORALINE + int((tiempo * 6) % 30)
    personajes.dibujar_coraline_chica(lienzo, x, Y_PISO + 10 - paso, True)


def dibujar_luciernagas(lienzo: pygame.Surface, tiempo: float) -> None:

    """LUCIERNAGAS QUE SE PRENDEN Y SE APAGAN SOBRE EL PASTO."""

    for k in range(12):
        x = 300 + (k * 53) % 330 + int(math.sin(tiempo * 0.8 + k) * 10)
        y = Y_PISO - 30 + (k * 23) % 60 + int(math.cos(tiempo * 0.6 + k * 2) * 6)
        luz = (math.sin(tiempo * 2 + k * 1.7) + 1) / 2
        if luz < 0.4:
            continue
        brillo(lienzo, (x, y), 5, (240, 250, 140), int(luz * 120))
        lienzo.set_at((x, y), mezclar((180, 200, 90), (255, 255, 200), luz))


def dibujar_eco(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GOLPE LEJANO: CADA TANTO SALEN DEL POZO UNOS ARCOS Y UN "PUM" CHIQUITO."""

    fase = tiempo % 5
    if fase > 1.5:
        return
    x, y = POZO[0], POZO[1] - 18
    for k in range(2):
        r = 6 + int(fase * 14) + k * 6
        color = mezclar((230, 220, 240), (60, 60, 70), min(1.0, fase / 1.5))
        pygame.draw.arc(lienzo, color, (x - r, y - r // 2, r * 2, r), 0.4, 2.7)

    letras = {"p": [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (0, 3)], "u": [(0, 0), (0, 1), (0, 2), (1, 2), (2, 0), (2, 1), (2, 2)],
              "m": [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (0, 1), (2, 1), (4, 1), (0, 2), (2, 2), (4, 2)]}
    px = x - 10
    color = mezclar((240, 230, 250), (60, 60, 70), min(1.0, fase / 1.5))
    for letra in "pum":
        for dx, dy in letras[letra]:
            lienzo.set_at((px + dx, y - 22 - int(fase * 6) + dy), color)
        px = px + (6 if letra == "m" else 4)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 300, 380, Y_PISO + 14, (50, 60, 44))
    dibujar_eco(lienzo, tiempo)
    dibujar_coraline(lienzo, tiempo)
    dibujar_luciernagas(lienzo, tiempo)
    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 560, ANCHO, Y_PISO + 40, (40, 48, 38))

    mostrar(ventana, lienzo)
