"""FONDO DIBUJADO CON CODIGO: "¡MAMA! ¡PAPA!" Y ALGO SE MUEVE EN EL SOTANO.

El pasillo de pasillo_sotano.py. Coraline grita llamando a sus papas: su
globo sale grande, pero las ondas de su voz se encogen y se las traga la
casa. Luego, desde la puerta del sotano, se oye un ruido: la puerta se
sacude, cae polvo del marco y salen rayitas de algo grande que se mueve
debajo de unas telas. Se usa en cap09_r10.

Lo que se mueve (ciclo de 6 s): el grito con sus ondas que se apagan; luego
el temblor de la puerta del sotano, el polvo y la luz que falla.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import pasillo_sotano
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

X_CORALINE = pasillo_sotano.X_CORALINE
Y_PISO = pasillo_sotano.Y_PISO
SOTANO = pasillo_sotano.SOTANO
BOCA = (X_CORALINE + 12, Y_PISO - 62)

CAPAS = {}


def dibujar_grito(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GLOBO DEL GRITO Y ONDAS QUE SALEN... PERO CADA VEZ MAS CHICAS: LA CASA SE TRAGA LA VOZ."""

    partes_ramas.globo_con_letras(lienzo, (498, 160), "¡MAMÁ! ¡PAPÁ!", BOCA, False, escala=2)

    for i in range(3):
        fase = (tiempo * 1.2 + i / 3) % 1
        radio = 6 + int(math.sin(fase * math.pi) * 16)
        alfa = int(200 * (1 - fase))
        capa = pygame.Surface((radio * 2 + 2, radio * 2 + 2), pygame.SRCALPHA)
        pygame.draw.arc(capa, (250, 240, 220, alfa), capa.get_rect(), -0.8, 0.8, 1)
        lienzo.blit(capa, (BOCA[0] + 4 - radio, BOCA[1] - radio))


def dibujar_ruido(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA PUERTA DEL SOTANO SE SACUDE, CAE POLVO DEL MARCO Y SALEN RAYITAS DE RUIDO."""

    sacude = int(math.sin(tiempo * 40) * 2)
    pasillo_sotano.dibujar_puerta(lienzo, tiempo * 6 + sacude)

    for i in range(6):
        y = SOTANO.y + int((tiempo * 50 + i * 13) % 50)
        x = SOTANO.x + 4 + (i * 7) % (SOTANO.width - 8)
        lienzo.set_at((x, y), (190, 180, 170))

    for lado in (-1, 1):
        x = SOTANO.centerx + lado * (SOTANO.width // 2 + 6)
        for i in range(3):
            y = SOTANO.y + 30 + i * 30
            pygame.draw.line(lienzo, (230, 220, 200), (x, y), (x + lado * 6, y - 3 + sacude))

    detalles_ramas.marca_sorpresa(lienzo, X_CORALINE + 2, Y_PISO - 94)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = pasillo_sotano.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 6

    lienzo = CAPAS["fijo"].copy()
    pasillo_sotano.dibujar_luz(lienzo, tiempo)

    if fase < 3.5:
        pasillo_sotano.dibujar_puerta(lienzo, tiempo)
        dibujar_grito(lienzo, tiempo)
    else:
        dibujar_ruido(lienzo, tiempo)

    mostrar(ventana, lienzo)
