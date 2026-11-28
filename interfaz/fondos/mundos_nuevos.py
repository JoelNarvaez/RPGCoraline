"""FONDO DIBUJADO CON CODIGO: UN MUNDO NUEVO CADA MANANA... HASTA QUE SE ACUERDA DE LOS BOTONES.

El atico del otro mundo (atico_voz.py). Coraline escucha a la voz: alrededor
de su cabeza flotan burbujas con mundos hechos para ella (los munditos de
atico_voz.py), cada vez mas brillantes. Suena bonito... demasiado. De pronto
las burbujas se revientan y en su nube aparece la cajita negra con los dos
botones y la aguja: Coraline se acuerda. Se usa en cap10_r01.

Lo que se mueve (ciclo de 9 s): las burbujas que suben y brillan, el
"reventon" y la nube con la cajita; la neblina y los ojos rojos.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import atico_otro
from interfaz.fondos import atico_voz
from interfaz.fondos import detalles_ramas

X_CORALINE = atico_voz.X_CORALINE
Y_PISO = atico_voz.Y_PISO
CABEZA = (X_CORALINE + 4, Y_PISO - 92)
BURBUJAS = [(436, 150), (480, 120), (526, 146)]
NUBE = pygame.Rect(470, 110, 70, 46)

CAPAS = {}


def dibujar_burbujas(lienzo: pygame.Surface, tiempo: float) -> None:

    """TRES BURBUJAS CON UN MUNDITO CADA UNA; SUBEN Y BAJAN Y SE VAN PONIENDO MAS BRILLANTES."""

    brillo = min(1.0, (tiempo % 9) / 5)

    for i, (x, y) in enumerate(BURBUJAS):
        y = y + int(math.sin(tiempo * 1.5 + i * 2) * 4)
        detalles_ramas.luz(lienzo, (x, y), 24, (255, 220, 240), int(10 + brillo * 40))
        pygame.draw.circle(lienzo, (250, 240, 250), (x, y), 15, 1)
        atico_voz.dibujar_mundito(lienzo, i, x, y, tiempo)
        lienzo.set_at((x - 8, y - 9), (255, 255, 255))


def dibujar_reventon(lienzo: pygame.Surface, fase: float) -> None:

    """LAS BURBUJAS SE REVIENTAN: RAYITAS QUE SALEN DE DONDE ESTABAN."""

    abre = int((fase - 6) * 30)
    for x, y in BURBUJAS:
        for i in range(6):
            angulo = i * math.pi / 3
            inicio = (x + int(math.cos(angulo) * (6 + abre)), y + int(math.sin(angulo) * (6 + abre)))
            fin = (x + int(math.cos(angulo) * (10 + abre)), y + int(math.sin(angulo) * (10 + abre)))
            pygame.draw.line(lienzo, (250, 230, 250), inicio, fin)


def dibujar_cajita(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA NUBE CON LA CAJITA NEGRA ABIERTA: DOS BOTONES NEGROS Y LA AGUJA CON HILO."""

    detalles_ramas.nube(lienzo, NUBE, CABEZA)

    x, y = NUBE.centerx, NUBE.centery + 2
    capa = capa_vacia()
    pygame.draw.rect(capa, (30, 26, 34), (x - 16, y - 4, 32, 12))
    pygame.draw.polygon(capa, (50, 44, 56), [(x - 16, y - 4), (x + 16, y - 4), (x + 12, y - 14), (x - 12, y - 14)])
    pegar_con_contorno(lienzo, capa)

    for dx in (-7, 3):
        pygame.draw.circle(lienzo, (10, 10, 14), (x + dx, y + 2), 4)
        pygame.draw.circle(lienzo, (120, 120, 130), (x + dx - 1, y + 1), 1)
    brilla = (250, 250, 255) if math.sin(tiempo * 6) > 0 else (180, 180, 190)
    pygame.draw.line(lienzo, brilla, (x + 10, y - 2), (x + 15, y + 6))
    pygame.draw.line(lienzo, (200, 40, 50), (x + 10, y - 2), (x + 4, y - 8))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = atico_voz.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 9

    lienzo = CAPAS["fijo"].copy()

    atico_otro.dibujar_luz_trampilla(lienzo, tiempo)
    atico_otro.dibujar_ojos_rojos(lienzo, tiempo, atico_voz.OJOS)
    atico_voz.dibujar_susurros(lienzo, tiempo)

    if fase < 6:
        dibujar_burbujas(lienzo, tiempo)
    elif fase < 6.4:
        dibujar_reventon(lienzo, fase)
    else:
        dibujar_cajita(lienzo, tiempo)
        detalles_ramas.marca_sorpresa(lienzo, CABEZA[0], CABEZA[1] - 2)

    atico_otro.dibujar_neblina(lienzo, tiempo)

    mostrar(ventana, lienzo)
