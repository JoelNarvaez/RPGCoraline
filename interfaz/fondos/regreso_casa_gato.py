"""FONDO DIBUJADO CON CODIGO: "PORQUE SOY UN GATO". JUNTOS REGRESAN A LA CASA.

Coraline y el gato caminan juntos de regreso, saliendo de la blancura hacia
la casa rosa (vista desde atras, completa), que se ve un poco mas adelante
con su pasto y sus arboles. Detras de ellos el mundo se sigue borrando.
Se usa en cap06_r23 ("espejo": true, como cap06_n02).

Lo que se mueve: los dos caminan en su lugar (rebotan), la blancura respira
y las motitas de pasto se deshacen detras de ellos.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import fin_del_mundo
from interfaz.fondos import mundo_blanco
from interfaz.fondos import personajes

Y_PISO = mundo_blanco.Y_PISO
X_CASA = 404
ANCHO_CASA = 110
X_GATO = 556
X_CORALINE = 600
INICIO_BLANCO = 540

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    mundo_blanco.dibujar_fondo(lienzo)

    capa = capa_vacia()
    fin_del_mundo.dibujar_arbol(capa, 300, 118, 0)
    mundo_blanco.dibujar_casa(capa, X_CASA, ANCHO_CASA)
    pegar_con_contorno(lienzo, capa)

    mundo_blanco.blancura(lienzo, INICIO_BLANCO, True, 140)
    fin_del_mundo.dibujar_arbol(lienzo, 620, 96, 0.9)

    brillo(lienzo, (X_CASA + 50, 180), 120, (255, 230, 230), 30)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    mundo_blanco.respiro(lienzo, INICIO_BLANCO, tiempo)

    rebote = int(abs(math.sin(tiempo * 5)) * 2)
    personajes.dibujar_gato(lienzo, X_GATO, Y_PISO + 4 - int(abs(math.sin(tiempo * 6)) * 2), False, tiempo)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 6 - rebote, False)

    for i in range(10):
        fase = (tiempo * 0.3 + i / 10) % 1
        x = X_CORALINE + 10 + int(fase * 50) + (i * 7) % 20
        y = Y_PISO + 4 + (i * 11) % 30 - int(fase * 30)
        if x < ANCHO:
            lienzo.set_at((x, y), (200, 220, 190))

    mostrar(ventana, lienzo)
