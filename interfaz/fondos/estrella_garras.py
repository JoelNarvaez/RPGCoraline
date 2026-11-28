"""FONDO DIBUJADO CON CODIGO: POR LA PIEDRA, LA RATA MAS GRANDE CARGA UNA ESTRELLA.

Desde los ojos de Coraline, como en vista_piedra.py: el atico de las ratas
al doble, con ratas negras por el piso. Por el agujero de la piedra las
ratas se ven grises, flacas y cansadas... menos la mas grande, que brilla en
las garras como si cargara una estrella. Se usa en cap10_r16.

Lo que se mueve: las ratas que van y vienen por el piso (afuera y por la
piedra), la piedra que las sigue y se queda en la grande, y la estrella que
destella.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import atico_otro
from interfaz.fondos import detalles_ramas
from interfaz.fondos import cocina_ramas
from interfaz.fondos import ratas_partes

ZONA = pygame.Rect(320, 150, ANCHO // 2, ALTO // 2)
Y_PISO = ratas_partes.Y_PISO
RATA_GRANDE = (540, Y_PISO - 2)
RATAS = [(440, 1.0), (500, 0.7), (580, 1.3), (610, 0.9)]          # (x de donde pasea, que tan rapido)

CAPAS = {}


def en_pantalla(x: float, y: float) -> tuple:

    return (int((x - ZONA.x) * 2), int((y - ZONA.y) * 2))


PUNTOS = [en_pantalla(460, Y_PISO - 10), en_pantalla(RATA_GRANDE[0] - 4, RATA_GRANDE[1] - 14),
          en_pantalla(RATA_GRANDE[0] - 4, RATA_GRANDE[1] - 14)]


def atico(lienzo: pygame.Surface) -> None:

    lienzo.blit(atico_otro.crear_cuarto(), (0, 0))


def dibujar_ratas(capa: pygame.Surface, tiempo: float, flacas: bool) -> None:

    """LAS RATAS QUE PASEAN, YA AGRANDADAS: SE DIBUJAN EN CHICO Y SE PEGAN AL DOBLE."""

    chica = pygame.Surface((ZONA.width, ZONA.height), pygame.SRCALPHA)

    for i, (x, rapido) in enumerate(RATAS):
        va = math.sin(tiempo * 0.5 * rapido + i * 2)
        px = x - ZONA.x + int(va * 18)
        mira = math.cos(tiempo * 0.5 * rapido + i * 2) > 0
        personajes.dibujar_rata_negra(chica, px, Y_PISO - ZONA.y - 2, mira, tiempo + i)

    # POR LA PIEDRA SE VEN GRISES Y VIEJAS: SE LES SUMA GRIS (LO TRANSPARENTE SIGUE TRANSPARENTE)
    if flacas:
        chica.fill((90, 90, 96), special_flags=pygame.BLEND_RGB_ADD)

    grande = RATA_GRANDE[0] - ZONA.x, RATA_GRANDE[1] - ZONA.y
    personajes.dibujar_rata_negra(chica, grande[0], grande[1], True, tiempo, 2)

    capa.blit(pygame.transform.scale(chica, (ANCHO, ALTO)), (0, 0))


def dibujar_estrella(capa: pygame.Surface, tiempo: float) -> None:

    x, y = en_pantalla(RATA_GRANDE[0] + 16, RATA_GRANDE[1] - 8)
    late = (math.sin(tiempo * 3) + 1) / 2

    detalles_ramas.luz(capa, (x, y), 50, (255, 240, 180), int(40 + late * 60))
    for i in range(8):
        angulo = i * math.pi / 4 + tiempo * 0.5
        largo = 10 + (i % 2) * 8 + int(late * 6)
        pygame.draw.line(capa, (255, 246, 210), (x, y), (x + int(math.cos(angulo) * largo), y + int(math.sin(angulo) * largo)), 2)
    pygame.draw.circle(capa, (255, 255, 240), (x, y), 5)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "afuera" not in CAPAS:
        CAPAS.update(cocina_ramas.preparar_vista(ZONA, atico, atico))

    tiempo = pygame.time.get_ticks() / 1000
    centro = cocina_ramas.recorrido(PUNTOS, tiempo, 3)

    verdad = CAPAS["verdad"].copy()
    dibujar_ratas(verdad, tiempo, True)
    dibujar_estrella(verdad, tiempo)

    # AFUERA DE LA PIEDRA TAMBIEN PASEAN LAS RATAS (NEGRAS, COMO SIEMPRE)
    afuera = CAPAS["afuera"].copy()
    dibujar_ratas(afuera, tiempo, False)

    vista = {"afuera": afuera, "mascara": CAPAS["mascara"]}

    mostrar(ventana, cocina_ramas.pegar_vista(vista, centro, verdad))
