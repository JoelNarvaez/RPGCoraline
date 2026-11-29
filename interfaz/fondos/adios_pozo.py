"""FONDO DIBUJADO CON CODIGO: "ADIOS". EL POZO NO CONTESTA, Y ESO ESTA MUY BIEN.

El claro con el pozo tapado de tablas (pozo_tablas.py), ya anocheciendo.
Coraline, parada junto al pozo, se inclina un poquito y le dice "ADIOS".
No sabe a quien: a la mano, a la llave o a la otra madre. Del pozo no sale
nada: solo tres puntitos de silencio que aparecen y se borran. Se usa en
cap13_r16.

Lo que se mueve: el globo del adios que se desvanece, los puntitos del
silencio, las luciernagas y el viento en el pasto.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import pozo_tablas
from interfaz.fondos import jardin_pozo
from interfaz.fondos import pozo_ramas
from interfaz.fondos import partes_ramas

Y_PISO = pozo_tablas.Y_PISO
POZO = pozo_tablas.POZO
X_CORALINE = POZO[0] + 50
CICLO = 6.0

CAPAS = {}


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        lienzo = pozo_ramas.atardecer("anochecer")
        inclinada = pygame.transform.rotate(personajes.sprite_coraline_chica(False), 6)
        lienzo.blit(inclinada, (X_CORALINE - inclinada.get_width() // 2, Y_PISO + 10 - inclinada.get_height()))
        CAPAS["fijo"] = lienzo

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % CICLO
    lienzo = CAPAS["fijo"].copy()

    pozo_tablas.dibujar_luciernagas(lienzo, tiempo)
    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 420, 640, Y_PISO + 30, (60, 70, 50))

    if fase < 2.5:
        partes_ramas.globo_con_letras(lienzo, (X_CORALINE - 6, Y_PISO - 110), "ADIÓS", (X_CORALINE - 6, Y_PISO - 92),
                                      False, escala=2)
    elif fase < 5.5:
        for i in range(min(3, int((fase - 2.5) / 0.6) + 1)):
            pygame.draw.rect(lienzo, (230, 226, 240), (POZO[0] - 10 + i * 9, POZO[1] - 30, 4, 4))

    mostrar(ventana, lienzo)
