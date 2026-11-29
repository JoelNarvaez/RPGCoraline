"""FONDO DIBUJADO CON CODIGO: LA TRAMPA DE LA COCINA, CERRADA... Y VACIA.

La cocina de verdad (cocina_sola.py) de noche, muy de cerca, a ras del
piso junto a la barra. La ratonera esta cerrada, pero no atrapo nada: solo
queda la madera rayada por unas (rayas que se marcan una por una) y el
queso intacto a un lado. Arriba, pegada en la barra, la notita de la mama:
"FUMIGADOR - MANANA". La luz de una linterna (la de Coraline) tiembla
sobre la trampa. Se usa en cap12_r14.

Lo que se mueve: la luz de la linterna que tiembla, las rayas de unas que
brillan una por una y el reloj de la cocina.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, mostrar
from interfaz.fondos import cocina_sola
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = cocina_sola.Y_PISO

CAMARA_X = 450
CAMARA_Y = 214
CAMARA_ANCHO = 180

TRAMPA = (520, 330)          # ya en la pantalla acercada
NOTA = pygame.Rect(452, 62, 96, 40)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    cocina = pygame.Surface((ANCHO, ALTO))
    cocina_sola.dibujar_cocina(cocina, False)

    # DE NOCHE: AZUL Y OSCURO
    cocina.fill((90, 100, 150), special_flags=pygame.BLEND_MULT)

    lienzo = detalles_ramas.camara(cocina, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)
    casa_ramas.trampa(lienzo, TRAMPA[0], TRAMPA[1], "cerrada", 5)

    # EL QUESITO, INTACTO, A UN LADO
    pygame.draw.polygon(lienzo, COLOR_CONTORNO, [(598, 332), (630, 332), (612, 310)])
    pygame.draw.polygon(lienzo, (250, 210, 80), [(601, 330), (627, 330), (612, 313)])
    pygame.draw.circle(lienzo, (210, 170, 50), (612, 324), 2)

    # LA NOTITA DE LA MAMA
    pygame.draw.rect(lienzo, COLOR_CONTORNO, NOTA.inflate(2, 2))
    pygame.draw.rect(lienzo, (250, 236, 140), NOTA)
    detalles_ramas.letras(lienzo, "FUMIGADOR", NOTA.x + 8, NOTA.y + 8, (80, 60, 60), 2)
    detalles_ramas.letras(lienzo, "MAÑANA", NOTA.x + 20, NOTA.y + 24, (80, 60, 60), 2)

    return lienzo


def dibujar_rayas(lienzo: pygame.Surface, tiempo: float) -> None:

    """RAYAS DE UNAS EN LA MADERA DE LA TRAMPA: SE MARCAN Y BRILLAN UNA POR UNA."""

    x, y = TRAMPA[0] - 60, TRAMPA[1] - 30
    cuantas = 1 + int(tiempo * 2) % 6
    for k in range(cuantas):
        dx = 10 + k * 18
        pygame.draw.line(lienzo, (110, 70, 40), (x + dx, y - 4), (x + dx + 10, y + 10), 3)
        pygame.draw.line(lienzo, (230, 200, 150), (x + dx + 1, y - 4), (x + dx + 11, y + 10), 1)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    tiembla = (int(math.sin(tiempo * 5) * 4), int(math.cos(tiempo * 4) * 3))
    detalles_ramas.luz(lienzo, (TRAMPA[0] + tiembla[0], TRAMPA[1] - 30 + tiembla[1]), 110, (255, 240, 190), 90)
    dibujar_rayas(lienzo, tiempo)

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
