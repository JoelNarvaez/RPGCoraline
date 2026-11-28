"""FONDO DIBUJADO CON CODIGO: "CORRE, CORALINE. CORRE YA".

El sotano con lo que queda del otro padre (padre_derretido.py). Lo intenta,
pero la orden de la otra madre le gana: sus brazos blandos tiemblan,
peleando por no ir hacia ella, y le grita a Coraline que corra. La luz se
pone roja como una alarma y Coraline da un paso atras, hacia la escalera.
Se usa en cap09_r14.

Lo que se mueve: los brazos que tiemblan rapido, el globo "¡CORRE!" que
late, la luz roja que prende y apaga y las rayas de Coraline echandose atras.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import sotano
from interfaz.fondos import padre_derretido
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = padre_derretido.Y_PISO
X_PADRE = padre_derretido.X_PADRE
ALTO_PADRE = padre_derretido.ALTO_PADRE
X_CORALINE = padre_derretido.X_CORALINE
CARA = (X_PADRE - 6, Y_PISO - ALTO_PADRE - 8)

CAPAS = {}


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = padre_derretido.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    sotano.dibujar_foco(lienzo, tiempo)

    # LOS BRAZOS TIEMBLAN MUY RAPIDO: SE USA UN TIEMPO "ACELERADO" PARA LA MASA
    sotano.dibujar_padre_derretido(lienzo, X_PADRE, Y_PISO, tiempo * 4, ALTO_PADRE + 6, True, 1)

    # LA ALARMA: TODO SE PONE ROJO Y SE APAGA
    if math.sin(tiempo * 6) > 0:
        detalles_ramas.oscurecer(lienzo, (150, 0, 20, 50))

    late = 1 if math.sin(tiempo * 10) > 0 else 0
    partes_ramas.globo_con_letras(lienzo, (476 + late, 170 - late), "¡CORRE, CORALINE!", (CARA[0] + 2, CARA[1] - 6),
                                  False, (226, 222, 214), (150, 20, 40), 2)

    detalles_ramas.lineas_movimiento(lienzo, X_CORALINE - 22, Y_PISO - 80, 40, True, (230, 220, 210))
    detalles_ramas.gotita(lienzo, X_CORALINE + 8, Y_PISO - 88)

    mostrar(ventana, lienzo)
