"""FONDO DIBUJADO CON CODIGO: UNA PATADA CON LA BOTA. TODO CAE AL POZO.

El pozo de cerca (mano_cae.py), con la boca abierta. Coraline quedo tirada
en el pasto, boca arriba, jadeando (nubecitas de aliento y gotitas), con
una bota todavia en alto despues de la patada. Arriba de la boca negra,
todo se va cayendo y haciendo chiquito: la mano que soltó el cordel, la
llave, el cordel y las tacitas, dando vueltas. Se usa en cap13_r14.

Lo que se mueve (ciclo de 4 s): la estrellita del golpe al principio, las
cosas que caen girando y se encogen en lo oscuro, y el jadeo de Coraline.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import jardin_pozo
from interfaz.fondos import mano_cae
from interfaz.fondos import cordel_tenso
from interfaz.fondos import pozo_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = mano_cae.Y_PISO
POZO = mano_cae.POZO
BOCA = mano_cae.BOCA
X_CORALINE = 444
CICLO = 4.0

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = cordel_tenso.crear_fijo().copy()
    acostada = pygame.transform.rotate(personajes.sprite_coraline_chica(True), 90)
    lienzo.blit(acostada, (X_CORALINE - acostada.get_width() // 2, Y_PISO + 4 - acostada.get_height()))
    return lienzo


def dibujar_caida(lienzo: pygame.Surface, fase: float, tiempo: float) -> None:

    """LA MANO, LA LLAVE Y LAS TACITAS CAEN AL CENTRO DE LA BOCA, GIRANDO Y ENCOGIENDOSE."""

    caida = min(1.0, fase / 3.0)
    if caida >= 1:
        return
    vieja = lienzo.get_clip()
    for k, (dx, dy) in enumerate([(-6, -30), (8, -24), (-20, -18), (20, -16)]):
        x = int(POZO[0] + dx * (1 - caida))
        y = int(POZO[1] + dy * (1 - caida) - 4)
        if caida > 0.4:
            lienzo.set_clip(BOCA)
        if k == 0:
            tamano = 2 if caida < 0.4 else 1
            personajes.dibujar_mano_otra_madre(lienzo, x, y + 6, True, tiempo * 4, tamano)
        elif k == 1:
            pozo_ramas.llave(lienzo, (x, y), tiempo * 6, max(4, int(14 * (1 - caida))))
        else:
            jardin_pozo.dibujar_tacita(lienzo, x, y, (120, 160, 220) if k == 2 else (230, 150, 170))
        lienzo.set_clip(vieja)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % CICLO
    lienzo = CAPAS["fijo"].copy()

    dibujar_caida(lienzo, fase, tiempo)

    # LA BOTA EN ALTO Y LA ESTRELLITA DEL GOLPE AL PRINCIPIO
    pygame.draw.rect(lienzo, COLOR_CONTORNO, (X_CORALINE + 42, Y_PISO - 30, 14, 12))
    pygame.draw.rect(lienzo, (240, 200, 56), (X_CORALINE + 43, Y_PISO - 29, 12, 10))
    if fase < 0.6:
        detalles_ramas.marca_sorpresa(lienzo, X_CORALINE + 62, Y_PISO - 26)

    # EL JADEO
    for k in range(2):
        sube = (tiempo * 1.6 + k * 0.5) % 1
        capa = pygame.Surface((10, 6), pygame.SRCALPHA)
        pygame.draw.ellipse(capa, (240, 240, 250, int(200 * (1 - sube))), capa.get_rect())
        lienzo.blit(capa, (X_CORALINE - 40 - int(sube * 8), Y_PISO - 22 - int(sube * 16)))
    partes_ramas.lagrimas(lienzo, X_CORALINE - 30, Y_PISO - 28, tiempo)

    mostrar(ventana, lienzo)
