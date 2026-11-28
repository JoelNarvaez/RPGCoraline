"""FONDO DIBUJADO CON CODIGO: "TE VAS A QUEDAR, PARA NO PERDERLOS OTRA VEZ".

La cocina del desayuno (cocina_ramas.py). La otra madre le dice a Coraline
que se va a quedar para no perder otra vez a sus padres. En su globo se ve
una bola de cristal con dos figuritas adentro (los papas de Coraline,
atrapados; es la bola que aparece en el cap. 11). Coraline aprieta los puños
debajo de la mesa: le tiemblan y le sale la venita de enojo. Se usa en
cap08_r08.

Lo que se mueve: la nieve dentro de la bola, los botones, las rayitas de los
puños que tiemblan y la venita que late.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import sala_actrices
from interfaz.fondos import desayuno_otra_madre
from interfaz.fondos import detalles_ramas
from interfaz.fondos import cocina_ramas

GLOBO = (540, 100)
PUNOS = (cocina_ramas.X_CORALINE + 12, 262)

CAPAS = {}


def dibujar_bola(lienzo: pygame.Surface, x: int, y: int) -> None:

    """BOLA DE CRISTAL CON BASE DE MADERA Y DOS FIGURITAS: PAPA (ALTO) Y MAMA (PELO NEGRO)."""

    capa = capa_vacia()
    pygame.draw.rect(capa, (110, 70, 50), (x - 8, y + 7, 16, 5))
    pygame.draw.circle(capa, (196, 216, 236), (x, y), 10)
    pegar_con_contorno(lienzo, capa)

    pygame.draw.rect(lienzo, (90, 90, 120), (x - 5, y - 2, 3, 8))         # papa
    pygame.draw.rect(lienzo, (230, 190, 160), (x - 5, y - 5, 3, 3))
    pygame.draw.rect(lienzo, (200, 190, 170), (x + 2, y, 3, 6))           # mama
    pygame.draw.rect(lienzo, (30, 26, 34), (x + 2, y - 3, 3, 3))
    pygame.draw.line(lienzo, (250, 250, 255), (x - 6, y - 6), (x - 4, y - 8))


def dibujar_nieve(lienzo: pygame.Surface, tiempo: float) -> None:

    """COPITOS QUE CAEN DENTRO DE LA BOLA (EL GLOBO ESTA AL DOBLE: CADA COPO MIDE 2 x 2)."""

    x, y = GLOBO
    for i in range(6):
        nx = x + (-7 + (i * 5) % 14 + int(math.sin(tiempo * 2 + i) * 1.5)) * 2
        ny = y + (-8 + int((tiempo * 6 + i * 3) % 15)) * 2
        pygame.draw.rect(lienzo, (255, 255, 255), (nx, ny, 2, 2))


def dibujar_punos(lienzo: pygame.Surface, tiempo: float) -> None:

    """LOS PUNOS APRETADOS ASOMAN BAJO EL MANTEL Y TIEMBLAN."""

    temblor = int(tiempo * 14) % 2
    x, y = PUNOS
    pygame.draw.circle(lienzo, (17, 31, 83), (x + temblor, y), 3)
    color = (250, 230, 200)
    for dy in (-4, 0, 4):
        pygame.draw.line(lienzo, color, (x + 6 + temblor, y + dy), (x + 9 + temblor, y + dy))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = cocina_ramas.crear_base("normal")

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    chocolate = desayuno_otra_madre.CHOCOLATE
    sala_actrices.dibujar_vapor(lienzo, chocolate[0], chocolate[1] - 10, tiempo)
    cocina_ramas.botones(lienzo, tiempo)

    cocina_ramas.globo_dibujo(lienzo, GLOBO, 28, 30, dibujar_bola)
    dibujar_nieve(lienzo, tiempo)
    dibujar_punos(lienzo, tiempo)

    if math.sin(tiempo * 4) > -0.2:
        cabeza = cocina_ramas.CABEZA_CORALINE
        detalles_ramas.marca_enojo(lienzo, cabeza[0] - 8, cabeza[1] + 8)

    mostrar(ventana, lienzo)
