"""FONDO DIBUJADO CON CODIGO: "¿DOLER? NI UN POQUITO".

Acercamiento a la otra madre en la cocina (cocina_propuesta.py), desde los
ojos de Coraline: su cara palida, la sonrisa y los botones enormes que
brillan. Pregunta "¿doler?" como si nunca hubiera oido la palabra y acerca
la cajita de los botones hasta casi tocar la pantalla. Se usa en cap04_r18.

Lo que se mueve: la cajita se acerca y se aleja un poquito (como si la
empujara hacia Coraline), los botones brillan y la vela parpadea.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import cocina_propuesta
from interfaz.fondos import aguja_cerca
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

X_MADRE = 520
CAMARA = (404, 104, 160)            # se agranda 4 veces: la cara queda a la derecha

CAPAS = {}


def crear_escena() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    cocina_propuesta.dibujar_pared(lienzo)
    cocina_propuesta.dibujar_ventana(lienzo)
    cocina_propuesta.dibujar_alacenas(lienzo)
    cocina_propuesta.dibujar_ollas(lienzo)
    cocina_propuesta.dibujar_iluminacion(lienzo)

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "normal")
    pegar_con_contorno(lienzo, capa)

    brillo(lienzo, (X_MADRE, 140), 50, (255, 210, 180), 40)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_escena()

    tiempo = pygame.time.get_ticks() / 1000

    escena = CAPAS["fijo"].copy()
    personajes.dibujar_botones(escena, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)

    lienzo = detalles_ramas.camara(escena, *CAMARA)
    detalles_ramas.oscurecer(lienzo, (30, 6, 16, 50))
    orillas_oscuras(lienzo)

    # LA CAJITA EN PRIMER PLANO, EMPUJADA HACIA CORALINE
    empuje = (math.sin(tiempo * 1.2) + 1) / 2
    u = 6 + int(empuje * 2)
    aguja_cerca.dibujar_cajita(lienzo, 500, ALTO - 13 * u - int(empuje * 10), u, True)

    # "¿DOLER?"
    if tiempo % 5 < 3.5:
        texto = "¿DOLER?"
        ancho = detalles_ramas.ancho_letras(texto, 2) + 16
        rect = pygame.Rect(552, 40, ancho, 22)
        detalles_ramas.burbuja(lienzo, rect, (520, 150))
        detalles_ramas.letras(lienzo, texto, rect.x + 8, rect.y + 6, (150, 20, 40), 2)

    mostrar(ventana, lienzo)
