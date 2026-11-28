"""FONDO DIBUJADO CON CODIGO: "¡ADIOS, CAROLINE!", DICEN A CORO.

La sala de las actrices (sala_ramas.py), sin la mesita. Coraline ya se va
(mira hacia la salida). Las dos vecinas se despiden a coro y muy contentas:
"¡ADIOS, CAROLINE!", con las manos moviendose. Coraline resopla con la
venita de enojo: se llama CORALINE. Se usa en cap01_r26.

Lo que se mueve: las rayitas del saludo de las dos, el resoplido de Coraline
(nubecita), la venita, el globo y los parpadeos.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import sala_ramas

Y_PISO = sala_ramas.Y_PISO
X_CORALINE = 430
BOCA_CORALINE = (X_CORALINE - 12, Y_PISO - 62)

CAPAS = {}


def dibujar_saludos(lienzo: pygame.Surface, tiempo: float) -> None:

    """ARQUITOS DE "ADIOS" JUNTO A LAS MANOS DE LAS DOS VECINAS, QUE VAN Y VIENEN."""

    for x, y in [(sala_ramas.X_FORCIBLE - 30, 186), (sala_ramas.X_SPINK - 30, 206)]:
        lado = 1 if math.sin(tiempo * 8) > 0 else -1
        pygame.draw.arc(lienzo, (250, 240, 220), (x - 8 + lado * 2, y - 8, 16, 12), 0.4, 2.7, 1)
        pygame.draw.arc(lienzo, (250, 240, 220), (x - 12 + lado * 2, y - 12, 24, 18), 0.6, 2.5, 1)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = sala_ramas.crear_sala("normal", "normal", False, False, x_coraline=X_CORALINE,
                                              coraline_mira_derecha=False)

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    sala_ramas.ojos(lienzo, tiempo)
    dibujar_saludos(lienzo, tiempo)

    if tiempo % 6 > 0.8:
        partes_ramas.globo_con_letras(lienzo, (548, 120), "¡ADIÓS, CAROLINE!", sala_ramas.boca_forcible(), False, escala=2)

    partes_ramas.vaho(lienzo, BOCA_CORALINE, tiempo, False)
    if math.sin(tiempo * 4) > -0.2:
        detalles_ramas.marca_enojo(lienzo, X_CORALINE + 6, Y_PISO - 96)

    mostrar(ventana, lienzo)
