"""FONDO DIBUJADO CON CODIGO: "LAS HOJAS NO MIENTEN".

La sala de las actrices (sala_ramas.py). La senorita Forcible detiene a
Coraline: no puede irse sin ver la taza ella misma. Le acerca la taza, y en
un circulo grande (como lupa) se ven las hojas de te en el fondo, que se
acomodan solas formando una mano de dedos largos. La senorita Spink, de
brazos cruzados, pone los ojos en blanco. Se usa en cap02_r19.

Lo que se mueve: las hojas que giran en la taza y se acomodan (ciclo de 6 s),
los ojos en blanco de Spink, el vapor y los parpadeos de Forcible.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import sala_ramas

LUPA = (470, 116)
RADIO = 30
TAZA = personajes.taza_forcible(sala_ramas.X_FORCIBLE)

# DONDE TERMINA CADA HOJITA: FORMAN UNA MANO (PALMA Y CINCO DEDOS LARGOS)
FORMA_MANO = [(0, 6), (-4, 4), (4, 4), (0, 2), (-8, -4), (-10, -10), (-4, -6), (-4, -14), (0, -6), (1, -16),
              (4, -6), (6, -14), (8, 0), (12, -4)]

CAPAS = {}


def dibujar_lupa(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL FONDO DE LA TAZA EN GRANDE: TE CLARITO Y HOJITAS QUE GIRAN Y LUEGO SE ACOMODAN EN UNA MANO."""

    capa = capa_vacia()
    pygame.draw.circle(capa, (246, 242, 236), LUPA, RADIO + 4)
    pegar_con_contorno(lienzo, capa)
    pygame.draw.circle(lienzo, (200, 160, 100), LUPA, RADIO)
    pygame.draw.circle(lienzo, (180, 140, 86), LUPA, RADIO, 2)

    fase = tiempo % 6
    acomodo = 0.0 if fase < 2 else min(1.0, (fase - 2) / 2)

    for i, (fx, fy) in enumerate(FORMA_MANO):
        angulo = tiempo * 2 + i * 0.9
        suelta = (LUPA[0] + math.cos(angulo) * (8 + i % 4 * 4), LUPA[1] + math.sin(angulo) * (8 + i % 4 * 4))
        final = (LUPA[0] + fx, LUPA[1] + fy)
        x = int(suelta[0] + (final[0] - suelta[0]) * acomodo)
        y = int(suelta[1] + (final[1] - suelta[1]) * acomodo)
        pygame.draw.rect(lienzo, (70, 50, 30), (x - 1, y - 1, 3, 2))

    # LA LINEA DE LA LUPA HASTA LA TAZA
    pygame.draw.line(lienzo, (246, 242, 236), (LUPA[0] + RADIO, LUPA[1] + 10), (TAZA[0] - 4, TAZA[1] - 4))


def dibujar_ojos_en_blanco(lienzo: pygame.Surface, tiempo: float) -> None:

    """SPINK PONE LOS OJOS EN BLANCO: LAS PUPILAS SE VAN HACIA ARRIBA Y REGRESAN."""

    arriba = math.sin(tiempo * 1.2) > 0
    for x, y in personajes.ojos_spink(sala_ramas.X_SPINK):
        pygame.draw.circle(lienzo, (250, 250, 246), (x, y), 3)
        pygame.draw.rect(lienzo, (40, 30, 30), (x - 1, y - (3 if arriba else 0), 2, 2))

    if arriba:
        detalles_ramas.lineas_movimiento(lienzo, sala_ramas.X_SPINK + 16, 170, 10, False, (240, 230, 220))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = sala_ramas.crear_sala("brazos_cruzados", "taza")

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    personajes.dibujar_ojos_forcible(lienzo, sala_ramas.X_FORCIBLE, tiempo, "taza", False)
    dibujar_ojos_en_blanco(lienzo, tiempo)
    dibujar_lupa(lienzo, tiempo)

    mostrar(ventana, lienzo)
