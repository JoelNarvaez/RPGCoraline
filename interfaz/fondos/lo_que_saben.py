"""FONDO DIBUJADO CON CODIGO: "LOS RATONES SABEN MUCHAS COSAS".

Muy de cerca, el anciano del atico en la escalera de afuera
(invitacion_circo.py): se rasca el bigote, pensativo, mientras el raton
del tamborcito le susurra al oido desde el hombro. En su nube, lo que
saben los ratones: Coraline con una estrella de valiente y la puerta
pequena cerrada con un candado y un corazoncito: ya no hay que
preocuparse. Se usa en cap13_r18.

Lo que se mueve: las ondas del susurro, el raton, la estrella que brilla,
los ojos del anciano y las rayitas de rascarse el bigote.
"""

import math

import pygame

from interfaz.fondos.pintura import COLOR_CONTORNO, mostrar
from interfaz.fondos import invitacion_circo
from interfaz.fondos import atico_ratones
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

CAMARA_X = 420
CAMARA_Y = 30
CAMARA_ANCHO = 220
ESCALA = 640 / CAMARA_ANCHO
NUBE = pygame.Rect(414, 8, 124, 80)

CAPAS = {}


def en_pantalla(punto: tuple) -> tuple:

    return (int((punto[0] - CAMARA_X) * ESCALA), int((punto[1] - CAMARA_Y) * ESCALA))


def dibujar_nube(lienzo: pygame.Surface, tiempo: float) -> None:

    detalles_ramas.nube(lienzo, NUBE, (NUBE.right + 20, NUBE.bottom + 40))

    # CORALINE CHIQUITA CON UNA ESTRELLA
    x, y = NUBE.x + 40, NUBE.centery + 6
    pygame.draw.circle(lienzo, (40, 50, 160), (x, y - 14), 8)
    pygame.draw.circle(lienzo, (236, 196, 168), (x, y - 12), 6)
    pygame.draw.rect(lienzo, (225, 174, 28), (x - 7, y - 5, 14, 18))
    brilla = 4 + int(abs(math.sin(tiempo * 3)) * 2)
    estrella = (x, y - 30)
    pygame.draw.polygon(lienzo, (250, 210, 80), [(estrella[0], estrella[1] - brilla), (estrella[0] + 2, estrella[1] - 2),
                                                 (estrella[0] + brilla, estrella[1]), (estrella[0] + 2, estrella[1] + 2),
                                                 (estrella[0], estrella[1] + brilla), (estrella[0] - 2, estrella[1] + 2),
                                                 (estrella[0] - brilla, estrella[1]), (estrella[0] - 2, estrella[1] - 2)])

    # LA PUERTA PEQUENA CON CANDADO Y CORAZONCITO
    puerta = pygame.Rect(NUBE.right - 56, NUBE.y + 22, 26, 38)
    pygame.draw.rect(lienzo, (110, 76, 60), puerta, border_top_left_radius=10, border_top_right_radius=10)
    pygame.draw.rect(lienzo, COLOR_CONTORNO, puerta, 1, border_top_left_radius=10, border_top_right_radius=10)
    pygame.draw.rect(lienzo, (200, 180, 90), (puerta.centerx - 5, puerta.centery, 10, 8))
    pygame.draw.arc(lienzo, (200, 180, 90), (puerta.centerx - 4, puerta.centery - 6, 8, 10), 0, math.pi, 2)
    detalles_ramas.corazon(lienzo, puerta.right + 2, puerta.y - 4, (236, 100, 120))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = invitacion_circo.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    casa = CAPAS["fijo"].copy()
    invitacion_circo.dibujar_raton_hombro(casa, tiempo)
    invitacion_circo.dibujar_ojos(casa, tiempo)

    lienzo = detalles_ramas.camara(casa, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)

    # EL SUSURRO: ONDITAS DEL HOMBRO AL OIDO
    hombro = en_pantalla((atico_ratones.HOMBRO_ANCIANO[0] + invitacion_circo.CORRIMIENTO, atico_ratones.HOMBRO_ANCIANO[1]))
    detalles_ramas.ondas(lienzo, (hombro[0] - 10, hombro[1] - 40), tiempo, (250, 246, 236), False, 3, 0.7)

    # SE RASCA EL BIGOTE
    if (tiempo % 1.2) < 0.6:
        boca = en_pantalla((invitacion_circo.X_ANCIANO, 104))
        for k in range(3):
            pygame.draw.line(lienzo, (250, 246, 236), (boca[0] - 40 - k * 6, boca[1] - 6 + k * 8), (boca[0] - 50 - k * 6, boca[1] - 10 + k * 8), 2)

    dibujar_nube(lienzo, tiempo)
    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
