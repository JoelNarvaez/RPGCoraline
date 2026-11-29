"""FONDO DIBUJADO CON CODIGO: LA TRAMPA VOLTEADA, MUY BIEN ACOMODADA. UNA BURLA.

El salon de manana, con luz clara (algo_bajo_muebles.py), con el sofa de
siempre. Frente al sofa, la ratonera amanecio boca abajo, derechita
y con el pedazo de queso puesto encima como adorno, igual que un regalo:
una burla. Coraline, en pijama, la mira con una venita de coraje. Se usa en
cap12_r15.

Lo que se mueve: el destellito sobre la trampa, la venita de Coraline, el
polvo en la luz de la manana.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import algo_bajo_muebles
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = algo_bajo_muebles.Y_PISO
SOFA_DX = 0
TRAMPA = (404, Y_PISO + 18)
X_CORALINE = 476

CAPAS = {}


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        lienzo = casa_ramas.salon_manana(SOFA_DX)
        casa_ramas.trampa(lienzo, TRAMPA[0], TRAMPA[1], "volteada", 2)
        detalles_ramas.dibujar_sprite(lienzo, detalles_ramas.sprite_pijama(False), X_CORALINE, Y_PISO + 10)
        CAPAS["fijo"] = lienzo

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    if (tiempo % 2) < 0.4:
        partes_ramas.chispas(lienzo, (TRAMPA[0], TRAMPA[1] - 22), 10, tiempo, (255, 250, 220), 4)
    if (tiempo % 1.4) < 0.9:
        detalles_ramas.marca_enojo(lienzo, X_CORALINE + 14, Y_PISO - 84)

    for k in range(10):
        avance = (tiempo * 0.04 + k / 10) % 1
        lienzo.set_at((int(620 - avance * 160), int(120 + avance * 160 + math.sin(tiempo + k) * 4)), (255, 250, 230))

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
