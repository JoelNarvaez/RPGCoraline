"""FONDO DIBUJADO CON CODIGO: "TIENES HASTA QUE YO ME ABURRA". SE RIE.

La cocina del desayuno (cocina_ramas.py). En la pared aparece un reloj
redondo cuyas manecillas giran sin control: aqui el tiempo no vale nada. La
otra madre se rie como si fuera un chiste ("JA JA") y a Coraline no le hace
gracia: tiene una nubecita gris encima. Se usa en cap08_r10.

Lo que se mueve: las manecillas que dan vueltas a distinta velocidad, el
"JA JA" que brinca, la nubecita de Coraline y los botones.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import sala_actrices
from interfaz.fondos import desayuno_otra_madre
from interfaz.fondos import partes_ramas
from interfaz.fondos import cocina_ramas

RELOJ = (500, 64)
RADIO = 16

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = cocina_ramas.crear_base("normal")

    capa = capa_vacia()
    pygame.draw.circle(capa, (150, 90, 60), RELOJ, RADIO + 3)
    pygame.draw.circle(capa, (250, 244, 226), RELOJ, RADIO)
    pegar_con_contorno(lienzo, capa)

    for i in range(12):
        angulo = i * math.pi / 6
        x = RELOJ[0] + int(math.cos(angulo) * (RADIO - 3))
        y = RELOJ[1] + int(math.sin(angulo) * (RADIO - 3))
        pygame.draw.rect(lienzo, (90, 70, 60), (x, y, 1, 1))

    return lienzo


def dibujar_manecillas(lienzo: pygame.Surface, tiempo: float) -> None:

    for velocidad, largo, grueso in [(5.0, RADIO - 4, 1), (-1.3, RADIO - 8, 2)]:
        angulo = tiempo * velocidad
        fin = (RELOJ[0] + int(math.cos(angulo) * largo), RELOJ[1] + int(math.sin(angulo) * largo))
        pygame.draw.line(lienzo, (40, 30, 30), RELOJ, fin, grueso)

    pygame.draw.circle(lienzo, (200, 40, 50), RELOJ, 2)


def dibujar_risa(lienzo: pygame.Surface, tiempo: float) -> None:

    for i in range(2):
        brinco = int(abs(math.sin(tiempo * 6 + i)) * 4)
        x = cocina_ramas.X_MADRE - 40 + i * 20
        y = 112 - i * 12 - brinco
        partes_ramas.letras_al_reves(lienzo, "JA", x, y, (240, 120, 140), 2)


def dibujar_nubecita(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA NUBE GRIS CHIQUITA SOBRE CORALINE, CON GOTAS QUE CAEN (NO LE HACE GRACIA)."""

    x, y = cocina_ramas.CABEZA_CORALINE
    y = y - 14 + int(math.sin(tiempo * 1.5) * 1.5)

    capa = capa_vacia()
    for dx, r in [(-6, 5), (0, 7), (7, 5)]:
        pygame.draw.circle(capa, (120, 124, 140), (x + dx, y), r)
    pegar_con_contorno(lienzo, capa)

    for i in range(3):
        gota = int((tiempo * 18 + i * 5) % 10)
        pygame.draw.line(lienzo, (150, 190, 230), (x - 5 + i * 5, y + 6 + gota), (x - 5 + i * 5, y + 7 + gota))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    chocolate = desayuno_otra_madre.CHOCOLATE
    sala_actrices.dibujar_vapor(lienzo, chocolate[0], chocolate[1] - 10, tiempo)
    cocina_ramas.botones(lienzo, tiempo)
    dibujar_manecillas(lienzo, tiempo)
    dibujar_risa(lienzo, tiempo)
    dibujar_nubecita(lienzo, tiempo)

    mostrar(ventana, lienzo)
