"""FONDO DIBUJADO CON CODIGO: "ESTO NO LO PODEMOS GUARDAR NOSOTRAS, LINDA".

Afuera de la puerta de las actrices (puerta_vecinas.py, cap. 2), pero ahora
la puerta verde esta abierta y de adentro sale la luz calida del
departamento. La senorita Spink abrio encantada, pero al ver la llave que
Coraline le ofrece se pone seria. Detras se asoma la naricita de un perro.
Se usa en cap13_r07.

Lo que se mueve: el brillo de la llave en la mano de Coraline, los ojos de
la senorita Spink, el perro que olfatea y el foquito del pasillo.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import puerta_vecinas
from interfaz.fondos import pozo_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = puerta_vecinas.Y_PISO
PUERTA = puerta_vecinas.PUERTA
X_SPINK = PUERTA.centerx + 4
X_CORALINE = 486
MANO = (X_CORALINE + 26, Y_PISO - 58)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    puerta_vecinas.dibujar_pasillo(lienzo)

    # LA PUERTA ABIERTA: ADENTRO, LA LUZ CALIDA DEL DEPARTAMENTO
    pygame.draw.rect(lienzo, (40, 26, 22), PUERTA.inflate(8, 4).move(0, -2))
    pygame.draw.rect(lienzo, (150, 70, 70), PUERTA)
    brillo(lienzo, PUERTA.center, 90, (255, 200, 140), 90)
    pygame.draw.polygon(lienzo, puerta_vecinas.COLOR_PUERTA, [PUERTA.topright, (PUERTA.right + 14, PUERTA.y + 6),
                                                             (PUERTA.right + 14, PUERTA.bottom + 2), PUERTA.bottomright])
    luz = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(luz, (255, 200, 140, 40), [PUERTA.bottomleft, PUERTA.bottomright, (PUERTA.right + 30, ALTO), (PUERTA.x - 60, ALTO)])
    lienzo.blit(luz, (0, 0))

    capa = capa_vacia()
    personajes.dibujar_spink(capa, X_SPINK, "normal")
    pegar_con_contorno(lienzo, capa)

    pozo_ramas.coraline_brazo(lienzo, X_CORALINE, Y_PISO + 2, True, MANO)

    pygame.draw.line(lienzo, (40, 34, 30), (470, 0), (470, 34))
    pygame.draw.circle(lienzo, (255, 230, 170), (470, 38), 4)
    orillas_oscuras(lienzo)
    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    personajes.dibujar_ojos_spink(lienzo, X_SPINK, tiempo, True)

    detalles_ramas.luz(lienzo, MANO, 14, (200, 210, 255), 60)
    pozo_ramas.llave(lienzo, MANO, math.pi / 2 + math.sin(tiempo * 2) * 0.2, 14)

    # LA NARICITA DE UN PERRO QUE OLFATEA ENTRE LAS PIERNAS DE SPINK
    olfatea = int(math.sin(tiempo * 8) * 1)
    pygame.draw.circle(lienzo, (20, 18, 24), (X_SPINK - 20 + olfatea, Y_PISO - 8), 4)
    lienzo.set_at((X_SPINK - 22 + olfatea, Y_PISO - 9), (120, 110, 130))

    partes_ramas.globo_con_letras(lienzo, (X_SPINK - 6, 120), "ESTO NO, LINDA", (X_SPINK - 2, 148), False, escala=2)

    mostrar(ventana, lienzo)
