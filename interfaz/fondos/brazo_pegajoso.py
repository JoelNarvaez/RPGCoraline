"""FONDO DIBUJADO CON CODIGO: UN JALON A LA LINTERNA Y UN ROCE FRIO Y PEGAJOSO.

El teatro abandonado (teatro_partes.py). Coraline ya tiene la linterna en la
mano; la criatura la rozo, fria y pegajosa, pero no la atrapo: le quedan
hilos de baba en la manga. Las dos voces gritan
algo que no se entiende (un globo con garabatos) y las canicas le chocan en
el bolsillo. Se usa en cap08_r17.

Lo que se mueve: la luz de la linterna que se bambolea en su mano, la baba
que gotea, el globo que tiembla y el
"clin" de las canicas.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import teatro_abandonado
from interfaz.fondos import detalles_ramas
from interfaz.fondos import teatro_partes

X_CORALINE = 452
Y_CORALINE = teatro_abandonado.Y_CORALINE
MANO = (X_CORALINE + 12, Y_CORALINE - 42)          # la mano de adelante del sprite de Coraline
BOLSILLO = (X_CORALINE - 4, Y_CORALINE - 38)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = teatro_partes.crear_base()
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_CORALINE, True)

    return lienzo


def dibujar_baba(lienzo: pygame.Surface, tiempo: float) -> None:

    """HILITOS DE BABA QUE LE QUEDARON EN LA MANGA, GOTEANDO."""

    for i in range(3):
        x = MANO[0] - 4 + i * 4
        y = MANO[1] - 14 - i * 3
        gota = int((tiempo * 10 + i * 4) % 10)
        pygame.draw.line(lienzo, (210, 220, 210), (x, y), (x, y + 2 + gota // 3))
        lienzo.set_at((x, y + 4 + gota), (220, 230, 220))


def dibujar_grito(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN GLOBO PALIDO CON GARABATOS (LAS DOS VOCES GRITANDO ALGO QUE NO SE ENTIENDE)."""

    temblor = int(math.sin(tiempo * 30) * 1.5)
    rect = pygame.Rect(520 + temblor, 96, 56, 26)
    detalles_ramas.burbuja(lienzo, rect, (teatro_partes.X_CRIATURA, teatro_partes.Y_ESCENARIO - 80), teatro_partes.COLOR_PALIDO)

    for i in range(4):
        x = rect.x + 8 + i * 11
        fase = tiempo * 6 + i
        puntos = [(x + k * 2, rect.y + 13 + int(math.sin(fase + k) * 4)) for k in range(5)]
        pygame.draw.lines(lienzo, (90, 50, 60), False, puntos)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    teatro_abandonado.dibujar_criatura(lienzo, tiempo, 0)

    dibujar_baba(lienzo, tiempo)
    angulo = -0.6 + math.sin(tiempo * 3) * 0.5
    teatro_partes.cono_de_luz(lienzo, MANO, angulo, 110, 0.18, 90)
    teatro_partes.dibujar_linterna(lienzo, MANO[0] + 2, MANO[1], angulo, True)

    dibujar_grito(lienzo, tiempo)
    teatro_abandonado.dibujar_ojos_perros(lienzo, tiempo, (230, 50, 50))

    # "CLIN": LAS CANICAS CHOCAN EN EL BOLSILLO
    if math.sin(tiempo * 7) > 0.7:
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            pygame.draw.line(lienzo, (255, 250, 220), (BOLSILLO[0] + dx * 3, BOLSILLO[1] + dy * 3),
                             (BOLSILLO[0] + dx * 5, BOLSILLO[1] + dy * 5))

    mostrar(ventana, lienzo)
