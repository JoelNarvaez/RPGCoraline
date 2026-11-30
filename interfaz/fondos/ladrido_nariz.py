"""FONDO DIBUJADO CON CODIGO: VOCES DETRAS DE LA PUERTA... Y UN LADRIDO EN LA NARIZ."""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import puerta_vecinas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

PUERTA = puerta_vecinas.PUERTA
X_CORALINE = puerta_vecinas.X_CORALINE
Y_PISO = puerta_vecinas.Y_PISO

CAPAS = {}


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = puerta_vecinas.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 7

    lienzo = CAPAS["fijo"].copy()
    puerta_vecinas.dibujar_luz_rendija(lienzo)
    puerta_vecinas.dibujar_nariz(lienzo, tiempo)

    boca = (PUERTA.centerx, PUERTA.y + 30)
    if fase < 2.5:
        partes_ramas.globo_con_letras(lienzo, (PUERTA.centerx - 20, PUERTA.y - 24), "DEBERÍA SABERLO", boca,
                                      False, (210, 236, 214), (40, 90, 60))
    elif fase < 5:
        partes_ramas.globo_con_letras(lienzo, (PUERTA.centerx - 10, PUERTA.y - 40), "LA VAN A ASUSTAR", boca,
                                      False, (232, 220, 244), (90, 60, 110))
    else:
        tamano = 2 + int(min(1.0, (fase - 5) * 4))
        temblor = int(math.sin(tiempo * 40) * 2)
        detalles_ramas.letras(lienzo, "¡GUAU!", PUERTA.x - 50 + temblor, Y_PISO - 40, (250, 250, 240), tamano)
        detalles_ramas.marca_sorpresa(lienzo, X_CORALINE + 2, Y_PISO - 92)
        detalles_ramas.lineas_movimiento(lienzo, X_CORALINE - 22, Y_PISO - 80, 30, True, (230, 220, 210))

    mostrar(ventana, lienzo)
