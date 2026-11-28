"""FONDO DIBUJADO CON CODIGO: LA MESA DEL DESAYUNO, POR LA PIEDRA, TIENE CIEN ANOS DE POLVO.

Desde los ojos de Coraline, como en vista_piedra.py: la mesa del desayuno al
doble, con los hot cakes, el chocolate, el jugo y las fresas. Por el agujero
de la piedra la mesa esta cubierta de polvo y telaranas, los platos vacios y
rotos, como si nadie hubiera comido ahi en cien anos. Se usa en cap08_r13.

Lo que se mueve: la piedra recorre la mesa (2.5 s en cada lugar); afuera
sube el vapor del chocolate y, por la piedra, una arana baja de su hilo.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import otra_cocina
from interfaz.fondos import desayuno_otra_madre
from interfaz.fondos import sala_actrices
from interfaz.fondos import cocina_ramas

ZONA = pygame.Rect(290, 150, ANCHO // 2, ALTO // 2)
X_MESA = desayuno_otra_madre.X_MESA

CAPAS = {}


def en_pantalla(x: float, y: float) -> tuple:

    return (int((x - ZONA.x) * 2), int((y - ZONA.y) * 2))


PUNTOS = [en_pantalla(X_MESA - 14, 226), en_pantalla(X_MESA + 18, 230), en_pantalla(X_MESA + 33, 234)]


def cocina_bonita(lienzo: pygame.Surface) -> None:

    otra_cocina.dibujar_cocina(lienzo)
    desayuno_otra_madre.dibujar_mesa_desayuno(lienzo)


def cocina_de_verdad(lienzo: pygame.Surface) -> None:

    """LA MESA VIEJA: MANTEL GRIS, PLATOS VACIOS Y ROTOS, POLVO Y TELARANAS."""

    otra_cocina.dibujar_cocina(lienzo)
    x = X_MESA
    pygame.draw.polygon(lienzo, (170, 160, 150), [(x - 34, 244), (x + 34, 244), (x + 38, otra_cocina.Y_PISO), (x - 38, otra_cocina.Y_PISO)])
    pygame.draw.ellipse(lienzo, (170, 160, 150), (x - 36, 238, 72, 12))

    hx, hy = desayuno_otra_madre.HOT_CAKES
    pygame.draw.ellipse(lienzo, (200, 196, 190), (hx - 12, hy + 1, 24, 6))
    pygame.draw.line(lienzo, (90, 80, 80), (hx - 4, hy + 2), (hx + 2, hy + 6))          # el plato roto
    cx, cy = desayuno_otra_madre.CHOCOLATE
    pygame.draw.rect(lienzo, (190, 186, 180), (cx - 5, cy - 8, 10, 9))
    pygame.draw.ellipse(lienzo, (60, 50, 50), (cx - 5, cy - 9, 10, 3))
    pygame.draw.rect(lienzo, (180, 180, 170), (x + 30, 228, 6, 11), 1)                   # el vaso vacio

    cocina_ramas.telaranas_y_polvo(lienzo, pygame.Rect(x - 38, 200, 80, 48))


def dibujar_arana(verdad: pygame.Surface, tiempo: float) -> None:

    """UNA ARANA QUE BAJA Y SUBE DE SU HILO SOBRE LA MESA (YA AGRANDADA)."""

    x = en_pantalla(X_MESA + 4, 0)[0]
    bajada = 60 + int((math.sin(tiempo * 0.8) + 1) * 50)

    pygame.draw.line(verdad, (200, 200, 205), (x, 0), (x, bajada))
    pygame.draw.circle(verdad, (30, 28, 30), (x, bajada + 4), 5)
    for lado in (-1, 1):
        for i in range(3):
            pygame.draw.line(verdad, (30, 28, 30), (x, bajada + 2 + i * 2), (x + lado * 9, bajada - 2 + i * 4))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "afuera" not in CAPAS:
        CAPAS.update(cocina_ramas.preparar_vista(ZONA, cocina_bonita, cocina_de_verdad))

    tiempo = pygame.time.get_ticks() / 1000
    centro = cocina_ramas.recorrido(PUNTOS, tiempo, 2.5)

    verdad = CAPAS["verdad"].copy()
    dibujar_arana(verdad, tiempo)

    lienzo = cocina_ramas.pegar_vista(CAPAS, centro, verdad)

    # EL VAPOR DEL CHOCOLATE (AFUERA DE LA PIEDRA), DIBUJADO AL DOBLE
    vapor = pygame.Surface((40, 50), pygame.SRCALPHA)
    sala_actrices.dibujar_vapor(vapor, 20, 46, tiempo)
    cx, cy = en_pantalla(desayuno_otra_madre.CHOCOLATE[0], desayuno_otra_madre.CHOCOLATE[1] - 10)
    lienzo.blit(pygame.transform.scale(vapor, (80, 100)), (cx - 40, cy - 92))

    mostrar(ventana, lienzo)
