"""FONDO DIBUJADO CON CODIGO: UNA TOS IMPACIENTE Y ORGULLOSA.

La escalera del otro mundo (escalera_otra.py). Coraline sigue sentada con
los ojos apretados (rayitas de esfuerzo junto a los ojos): no quiere ver otra
rata ni otra trampa. Desde lo oscuro, abajo, alguien muy orgulloso tose para
que lo miren: "COF" cada vez mas grande y mas seguido, y dos ojos azules que
se entrecierran de impaciencia. Se usa en cap10_r03.

Lo que se mueve: los "COF" que salen cada vez mas grandes (ciclo de 6 s), los
ojos del gato que se entrecierran, las rayitas de Coraline y el polvo.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import escalera_otra
from interfaz.fondos import detalles_ramas

X_CORALINE = escalera_otra.X_CORALINE
Y_DESCANSO = escalera_otra.Y_DESCANSO
OJOS_GATO = escalera_otra.OJOS_GATO

CAPAS = {}


def dibujar_tos(lienzo: pygame.Surface, tiempo: float) -> None:

    """TRES "COF" QUE SALEN DE DONDE ESTA EL GATO; CADA UNO MAS GRANDE QUE EL ANTERIOR."""

    fase = tiempo % 6

    for i in range(3):

        inicio = 0.6 + i * 1.4
        if fase < inicio:
            continue

        vida = (fase - inicio) / 1.6
        if vida > 1:
            continue

        escala = 1 + i
        capa = pygame.Surface((detalles_ramas.ancho_letras("COF", escala) + 2, 6 * escala), pygame.SRCALPHA)
        detalles_ramas.letras(capa, "COF", 1, 0, (230, 226, 240, 255), escala)
        capa.set_alpha(int(255 * (1 - vida)))
        lienzo.blit(capa, (OJOS_GATO[0] - 40 - i * 14, OJOS_GATO[1] - 20 - i * 16 - int(vida * 12)))


def dibujar_ojos(lienzo: pygame.Surface, tiempo: float) -> None:

    """LOS OJOS AZULES DEL GATO EN LO OSCURO: SE ENTRECIERRAN, MUY DIGNOS."""

    abiertos = 2 if math.sin(tiempo * 1.5) > 0 else 1
    for dx in (-5, 5):
        pygame.draw.rect(lienzo, (120, 190, 240), (OJOS_GATO[0] + dx - 2, OJOS_GATO[1] - abiertos // 2, 4, abiertos))


def dibujar_aprieta(lienzo: pygame.Surface, tiempo: float) -> None:

    """RAYITAS JUNTO A LOS OJOS APRETADOS DE CORALINE, QUE TIEMBLAN."""

    temblor = int(tiempo * 12) % 2
    x, y = X_CORALINE + 18, Y_DESCANSO - 52
    for i in range(3):
        pygame.draw.line(lienzo, (240, 230, 210), (x + temblor, y - 3 + i * 3), (x + 4 + temblor, y - 4 + i * 4))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = escalera_otra.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    escalera_otra.dibujar_polvo(lienzo, tiempo)
    dibujar_ojos(lienzo, tiempo)
    dibujar_tos(lienzo, tiempo)
    dibujar_aprieta(lienzo, tiempo)

    mostrar(ventana, lienzo)
