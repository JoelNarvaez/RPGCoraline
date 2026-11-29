"""FONDO DIBUJADO CON CODIGO: AL BORDE. LA OSCURIDAD DEL POZO JUSTO DEBAJO.

Vista desde arriba, como desde los ojos de Coraline (igual que
pozo_jardin.py, pero muchisimo mas cerca): el aro de piedras con musgo
ocupa casi toda la pantalla y en medio hay un negro que no se acaba. El
cordel baja hacia lo oscuro y alla abajo, chiquita, la mano blanca tira de
el. Abajo, en la orilla, se ven los guantes de Coraline aferrados al pasto
y unas briznas que se arrancan: se esta resbalando. Se usa en cap13_r13.

Lo que se mueve: la mano que tira (y el cordel que se tensa), los guantes
que resbalan, las briznas que caen al pozo y un mareo que hace "latir" la
oscuridad.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, mezclar, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import jardin_pozo
from interfaz.fondos import pozo_jardin
from interfaz.fondos import partes_ramas

CENTRO = (528, 160)
RADIO = 118

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    """PASTO DESDE ARRIBA (EL DE pozo_jardin.py) CON UN ARO DE PIEDRAS ENORME."""

    lienzo = pozo_jardin.crear_fijo().copy()
    pygame.draw.circle(lienzo, (60, 80, 50), (CENTRO[0] + 6, CENTRO[1] + 8), RADIO + 22)
    for k in range(28):
        angulo = k * math.pi / 14
        px = CENTRO[0] + int(math.cos(angulo) * (RADIO + 6))
        py = CENTRO[1] + int(math.sin(angulo) * (RADIO + 6))
        pygame.draw.circle(lienzo, COLOR_CONTORNO, (px, py), 15)
        pygame.draw.circle(lienzo, jardin_pozo.COLOR_PIEDRA if k % 2 else jardin_pozo.COLOR_PIEDRA_OSCURA, (px, py), 14)
        if k % 3 == 0:
            pygame.draw.circle(lienzo, (90, 130, 70), (px - 4, py - 4), 5)
    for r in range(RADIO - 4, 0, -6):
        pygame.draw.circle(lienzo, mezclar((26, 24, 30), (0, 0, 2), 1 - r / RADIO), CENTRO, r)
    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    # EL MAREO: UN ARO OSCURO QUE SE ABRE Y SE CIERRA ADENTRO
    late = int((math.sin(tiempo * 2) + 1) * 8)
    pygame.draw.circle(lienzo, (40, 36, 46), CENTRO, 40 + late, 1)

    # LA MANO ALLA ABAJO, CHIQUITA, Y EL CORDEL
    tira = int(math.sin(tiempo * 5) * 3)
    abajo = (CENTRO[0] + 6, CENTRO[1] + 6 + tira)
    personajes.dibujar_mano_otra_madre(lienzo, abajo[0], abajo[1] + 6, True, tiempo * 3, 1)
    guantes = [(486, ALTO - 26), (566, ALTO - 22)]
    pygame.draw.lines(lienzo, (236, 226, 206), False, [((guantes[0][0] + guantes[1][0]) // 2, ALTO - 30), abajo], 2)

    # BRIZNAS QUE CAEN AL POZO
    for k in range(5):
        fase = (tiempo * 0.6 + k / 5) % 1
        x = int(500 + k * 12 + (CENTRO[0] - 500 - k * 12) * fase)
        y = int(ALTO - 50 + (CENTRO[1] - ALTO + 50) * fase)
        color = mezclar((120, 170, 80), (20, 20, 26), fase)
        pygame.draw.line(lienzo, color, (x, y), (x + 2, y - 3))

    # LOS GUANTES DE CORALINE, AFERRADOS A LA ORILLA, RESBALANDO
    resbala = int((tiempo * 4) % 6)
    for x, y in guantes:
        y = y - resbala
        pygame.draw.rect(lienzo, COLOR_CONTORNO, (x - 15, y - 3, 30, 40))
        pygame.draw.rect(lienzo, personajes.CORALINE_COLORES["B"], (x - 14, y + 10, 28, 30))
        pygame.draw.ellipse(lienzo, COLOR_CONTORNO, (x - 14, y - 12, 28, 22))
        pygame.draw.ellipse(lienzo, personajes.CORALINE_COLORES["E"], (x - 13, y - 11, 26, 20))
        for i in range(4):
            pygame.draw.rect(lienzo, personajes.CORALINE_COLORES["F"], (x - 11 + i * 6, y - 15, 5, 7))
        pygame.draw.line(lienzo, (90, 70, 50), (x - 10, y + 6), (x + 10, y + 16), 2)

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
