"""FONDO DIBUJADO CON CODIGO: SE RIEN COMO SI FUERA UNA PREGUNTA TONTA (EL ECO DEL OTRO PADRE).

El cuarto del otro mundo (otro_cuarto.py) con la otra madre, que trae una
rebanada de pastel de postre. Se rie ("JA JA") como si Coraline hubiera
preguntado algo muy tonto, y el otro padre se rie tambien... un segundo
despues, igualito, como un eco. En el rincon, una rata negra la mira con su
ojo rojo. Se usa en cap03_r06.

Lo que se mueve (ciclo de 4 s): la risa de la madre y, un segundo despues, la
del padre; las ratas de otro_cuarto.py, el robotito y los botones.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import otro_cuarto
from interfaz.fondos import sala_actrices
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

X_MADRE = 516
X_PADRE = otro_cuarto.X_PADRE
X_CORALINE = otro_cuarto.X_CORALINE

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    otro_cuarto.dibujar_cuarto(lienzo, False)

    capa = capa_vacia()
    personajes.dibujar_otro_padre(capa, X_PADRE, "normal")
    personajes.dibujar_otra_madre(capa, X_MADRE, "normal")
    pegar_con_contorno(lienzo, capa)

    # LA REBANADA DE PASTEL EN UN PLATITO, EN LA MANO DE LA MADRE
    capa = capa_vacia()
    x, y = X_MADRE - 26, 222
    pygame.draw.ellipse(capa, (246, 244, 240), (x - 9, y + 4, 18, 5))
    pygame.draw.polygon(capa, (240, 200, 210), [(x - 7, y + 5), (x + 7, y + 5), (x + 7, y - 3), (x - 7, y + 1)])
    pygame.draw.line(capa, (120, 60, 50), (x - 7, y + 2), (x + 7, y), 2)
    pygame.draw.circle(capa, (220, 40, 60), (x + 4, y - 5), 2)
    pegar_con_contorno(lienzo, capa)

    sala_actrices.dibujar_coraline(lienzo, X_CORALINE)
    brillo(lienzo, otro_cuarto.PUERTA.center, 110, (255, 210, 150), 50)
    partes_ramas.orillas(lienzo)

    return lienzo


def risa(lienzo: pygame.Surface, x: int, y: int, tiempo: float) -> None:

    for i in range(2):
        brinco = int(abs(math.sin(tiempo * 6 + i)) * 3)
        detalles_ramas.letras(lienzo, "JA", x + i * 18, y - i * 8 - brinco, (240, 140, 170), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 4

    lienzo = CAPAS["fijo"].copy()
    otro_cuarto.dibujar_ratas(lienzo, tiempo)
    otro_cuarto.dibujar_robot(lienzo, tiempo)
    personajes.dibujar_botones(lienzo, personajes.ojos_otro_padre(X_PADRE), tiempo, True)
    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)

    if fase < 2.5:
        risa(lienzo, X_MADRE - 24, 126, tiempo)
    if 1 < fase < 3.5:
        risa(lienzo, X_PADRE - 20, 112, tiempo - 1)

    mostrar(ventana, lienzo)
