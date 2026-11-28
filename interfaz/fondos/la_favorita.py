"""FONDO DIBUJADO CON CODIGO: LA RATA FAVORITA NUNCA SE DESCUIDA.

El atico de las ratas (ratas_partes.py, sin el hombre de ratas). La rata mas
grande, con un monito rojo en el cuello (es la favorita de ella), espera junto
a la puerta con la canica brillando entre las garras, sin quitarle el ojo de
encima a Coraline. Cuando Coraline se acerca, se escurre por la puerta. Se usa
en cap10_r17.

Lo que se mueve (ciclo de 6 s): Coraline espera; el ojo rojo de la rata la
sigue; Coraline da un paso y la rata se escapa por la puerta; las ratas de la
viga y la neblina.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import atico_otro
from interfaz.fondos import atico_ratas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import ratas_partes

Y_PISO = ratas_partes.Y_PISO
PUERTA = ratas_partes.PUERTA
X_CORALINE = 440
RATA = (PUERTA.x - 26, Y_PISO - 2)

CAPAS = {}


def dibujar_monito(lienzo: pygame.Surface, x: int, y: int) -> None:

    """MONITO ROJO EN EL CUELLO DE LA RATA: LA CONSENTIDA DE ELLA."""

    pygame.draw.polygon(lienzo, (210, 40, 60), [(x - 4, y - 3), (x, y), (x - 4, y + 3)])
    pygame.draw.polygon(lienzo, (210, 40, 60), [(x + 4, y - 3), (x, y), (x + 4, y + 3)])
    pygame.draw.rect(lienzo, (240, 90, 100), (x - 1, y - 1, 2, 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = ratas_partes.crear_base(0)

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 6

    lienzo = CAPAS["fijo"].copy()

    atico_ratas.dibujar_ratas_viga(lienzo, tiempo)

    # CORALINE ESPERA Y LUEGO DA UN PASO HACIA LA RATA
    paso = 0 if fase < 3.5 else min(1.0, (fase - 3.5) / 0.5)
    x_coraline = X_CORALINE + int(paso * 26)
    personajes.dibujar_coraline_chica(lienzo, x_coraline, Y_PISO, True)

    if fase < 4:
        ratas_partes.dibujar_rata_canica(lienzo, RATA[0], RATA[1], False, tiempo)
        dibujar_monito(lienzo, RATA[0] - 10, RATA[1] - 14)
        if fase < 3.5 and math.sin(tiempo * 2) > 0:
            detalles_ramas.marca_sorpresa(lienzo, RATA[0] - 6, RATA[1] - 26, (240, 120, 120))
    elif fase < 4.6:
        avance = (fase - 4) / 0.6
        x = int(RATA[0] + (PUERTA.centerx + 10 - RATA[0]) * avance)
        ratas_partes.dibujar_rata_canica(lienzo, x, RATA[1], True, tiempo * 3)
        detalles_ramas.lineas_movimiento(lienzo, x - 24, RATA[1] - 20, 16, True, (200, 190, 220))
    else:
        detalles_ramas.gotita(lienzo, x_coraline - 10, Y_PISO - 88)

    atico_otro.dibujar_neblina(lienzo, tiempo)

    mostrar(ventana, lienzo)
