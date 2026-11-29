"""FONDO DIBUJADO CON CODIGO: "¿MAS TE, SENORITA MUNECA?". ALGO SE ACERCA DE PUNTITAS.

La fiesta de te encima del pozo (te_pozo.py). Coraline, sentada, levanta un
pastelito de juguete y habla con su voz mas alegre, casi gritando (ondas
grandes): "¿MAS TE?". Mientras, entre el pasto alto de la izquierda, algo se
mueve muy despacio: el pasto se abre en una fila que avanza hacia el
mantel, como si alguien se acercara de puntitas. Se usa en cap13_r10.

Lo que se mueve: la fila de pasto que se sacude y avanza, las ondas de la
voz, el pastelito, el vapor de la tetera y las munecas.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import te_pozo
from interfaz.fondos import jardin_pozo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = te_pozo.Y_PISO
X_CORALINE = te_pozo.X_CORALINE
PASTELITO = (X_CORALINE + 18, Y_PISO - 40)

CAPAS = {}


def dibujar_pasto_que_avanza(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA FRANJA DE PASTO ALTO; UN PEDACITO SE SACUDE Y VA AVANZANDO HACIA EL MANTEL."""

    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 300, 460, Y_PISO + 24)
    avance = (tiempo * 0.15) % 1
    x = int(310 + avance * 130)
    sacude = int(math.sin(tiempo * 25) * 2)
    for k in range(6):
        pygame.draw.line(lienzo, (96, 146, 64), (x - 8 + k * 3, Y_PISO + 24), (x - 8 + k * 3 + sacude, Y_PISO + 8))
    for k in range(4):
        atras = x - 14 - k * 12
        if atras > 300:
            pygame.draw.line(lienzo, (70, 104, 50), (atras, Y_PISO + 24), (atras + 2, Y_PISO + 18))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = te_pozo.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    te_pozo.dibujar_vapor(lienzo, tiempo)
    dibujar_pasto_que_avanza(lienzo, tiempo)

    # EL PASTELITO DE JUGUETE EN ALTO
    capa = capa_vacia()
    pygame.draw.line(capa, personajes.CORALINE_COLORES["B"], (X_CORALINE + 6, Y_PISO - 22), PASTELITO, 4)
    pygame.draw.rect(capa, (240, 200, 150), (PASTELITO[0] - 5, PASTELITO[1] - 8, 10, 6))
    pygame.draw.rect(capa, (250, 240, 250), (PASTELITO[0] - 5, PASTELITO[1] - 10, 10, 3))
    pygame.draw.circle(capa, (220, 40, 60), (PASTELITO[0], PASTELITO[1] - 12), 2)
    pegar_con_contorno(lienzo, capa)

    detalles_ramas.ondas(lienzo, (X_CORALINE + 16, Y_PISO - 56), tiempo * 1.5, (250, 246, 236), True, 3, 1.1)
    partes_ramas.globo_con_letras(lienzo, (X_CORALINE + 54, Y_PISO - 92), "¿MÁS TÉ?", (X_CORALINE + 16, Y_PISO - 62),
                                  False, escala=2)

    mostrar(ventana, lienzo)
