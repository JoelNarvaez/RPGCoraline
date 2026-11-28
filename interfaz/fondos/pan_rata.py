"""FONDO DIBUJADO CON CODIGO: PAN PARA UNA RATA (QUE NI VOLTEA).

El atico con el hombre de ratas (ratas_partes.py). Coraline le ofrece un
pedazo de pan a la rata mas grande. La rata ni voltea:
aprieta la canica que brilla como estrella entre las garras y se escurre
por la puerta entreabierta del atico. Se usa en cap10_r02.

Lo que se mueve (ciclo de 6 s): la rata con la canica corre del centro a la
puerta y desaparece; el pan en la mano de Coraline que tiembla tantito, las
migajas y el hombre de ratas que se remueve.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import detalles_ramas
from interfaz.fondos import ratas_partes

Y_PISO = ratas_partes.Y_PISO
X_CORALINE = 400
MANO = (X_CORALINE + 12, Y_PISO - 40)            # la mano de adelante del sprite de Coraline
PUERTA = ratas_partes.PUERTA

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = ratas_partes.crear_base(X_CORALINE)

    return lienzo


def dibujar_pan(lienzo: pygame.Surface, tiempo: float) -> None:

    temblor = int(math.sin(tiempo * 12))
    x, y = MANO[0] + 4, MANO[1] - 2 + temblor
    capa = capa_vacia()
    pygame.draw.ellipse(capa, (200, 150, 90), (x - 6, y - 4, 12, 8))
    pygame.draw.ellipse(capa, (240, 210, 160), (x - 3, y - 2, 6, 3))
    pegar_con_contorno(lienzo, capa)

    for i in range(2):
        caida = int((tiempo * 30 + i * 9) % 18)
        lienzo.set_at((x - 2 + i * 4, y + 5 + caida), (220, 180, 120))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 6

    lienzo = CAPAS["fijo"].copy()

    ratas_partes.hombre_entero(lienzo, tiempo)
    dibujar_pan(lienzo, tiempo)

    # LA RATA: PRIMERO SE QUEDA FRENTE AL PAN SIN VOLTEAR, LUEGO SE ESCURRE HACIA LA PUERTA
    if fase < 2.5:
        ratas_partes.dibujar_rata_canica(lienzo, MANO[0] + 50, Y_PISO - 2, True, tiempo)
    elif fase < 4.5:
        avance = (fase - 2.5) / 2
        x = int(MANO[0] + 50 + (PUERTA.centerx - MANO[0] - 50) * avance)
        ratas_partes.dibujar_rata_canica(lienzo, x, Y_PISO - 2, True, tiempo * 3)
        detalles_ramas.lineas_movimiento(lienzo, x - 24, Y_PISO - 20, 16, True, (200, 190, 220))

    if fase > 4.5:
        detalles_ramas.gotita(lienzo, X_CORALINE - 10, Y_PISO - 88)

    mostrar(ventana, lienzo)
