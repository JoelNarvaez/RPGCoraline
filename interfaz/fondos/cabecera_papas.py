"""FONDO DIBUJADO CON CODIGO: A MEDIANOCHE, ENTRE SUS PAPAS... DEDOS EN LA CABECERA.

La recamara de los papas a medianoche (recamara_papas.py, cap. 1). Coraline
duerme en medio de sus papas, con la cobija hasta la nariz, pero tiene los
ojos muy abiertos: muy cerca, sobre la cabecera de madera, unos dedos
blancos de unas rojas tamborilean ("TAC TAC"). La mano no les tiene miedo.
Los papas siguen dormidos. Se usa en cap12_r17.

Lo que se mueve: los dedos que tamborilean en la cabecera, los "TAC", las
"z" de la mama, la cobija que respira y los ojos de Coraline que tiemblan.
"""

import math

import pygame

from interfaz.fondos.pintura import COLOR_CONTORNO, capa_vacia, pegar_con_contorno, mezclar, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import recamara_papas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

CAMA = recamara_papas.CAMA
CABECERA = recamara_papas.CABECERA
CABEZA_CORALINE = (580, 236)

CAMARA_X = 380
CAMARA_Y = 150
CAMARA_ANCHO = 260

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((640, 360))
    recamara_papas.dibujar_cuarto(lienzo)
    recamara_papas.dibujar_cama(lienzo)
    return lienzo


def crear_cabezas() -> pygame.Surface:

    """LAS TRES CABEZAS EN LAS ALMOHADAS: LA MAMA, CORALINE EN MEDIO Y EL PAPA."""

    capa = capa_vacia()
    for x in (550, 580, 606):
        pygame.draw.ellipse(capa, (200, 204, 220), (x - 13, CAMA.y - 8, 26, 12))

    pygame.draw.circle(capa, (28, 24, 32), (550, 236), 9)

    x, y = CABEZA_CORALINE
    pygame.draw.circle(capa, personajes.PIEL, (x, y), 8)
    pygame.draw.ellipse(capa, personajes.PELO, (x - 10, y - 12, 20, 12))
    pygame.draw.rect(capa, personajes.PELO, (x - 10, y - 6, 4, 10))

    x, y = 608, 238
    pygame.draw.circle(capa, personajes.PADRE_PIEL, (x, y), 9)
    pygame.draw.ellipse(capa, personajes.PADRE_PELO, (x - 4, y - 11, 16, 10))
    pygame.draw.line(capa, COLOR_CONTORNO, (x - 6, y), (x - 2, y))

    cabezas = capa_vacia()
    pegar_con_contorno(cabezas, capa)
    return cabezas


def dibujar_ojos_coraline(lienzo: pygame.Surface, tiempo: float) -> None:

    x, y = CABEZA_CORALINE
    tiembla = int(math.sin(tiempo * 20))
    for dx in (-4, 2):
        pygame.draw.rect(lienzo, (248, 244, 236), (x + dx + tiembla, y - 3, 3, 3))
        lienzo.set_at((x + dx + 1 + tiembla, y - 2), (20, 20, 30))


def dibujar_dedos(lienzo: pygame.Surface, tiempo: float) -> None:

    """CUATRO DEDOS BLANCOS APOYADOS ARRIBA DE LA CABECERA, TAMBORILEANDO UNO TRAS OTRO."""

    for i in range(4):
        x = CABECERA.x + 2 + i * 4
        sube = 3 if math.sin(tiempo * 12 - i * 1.3) > 0.4 else 0
        pygame.draw.rect(lienzo, COLOR_CONTORNO, (x - 1, CABECERA.y - 8 - sube, 5, 9))
        pygame.draw.rect(lienzo, personajes.MANO_HUESO, (x, CABECERA.y - 7 - sube, 3, 8))
        pygame.draw.rect(lienzo, personajes.MANO_UNAS, (x, CABECERA.y - 7 - sube, 3, 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()
        CAPAS["cabezas"] = crear_cabezas()

    tiempo = pygame.time.get_ticks() / 1000
    cuarto = CAPAS["fijo"].copy()

    recamara_papas.dibujar_cobija(cuarto, tiempo)
    cuarto.blit(CAPAS["cabezas"], (0, 0))
    dibujar_ojos_coraline(cuarto, tiempo)
    dibujar_dedos(cuarto, tiempo)
    recamara_papas.dibujar_zetas(cuarto, tiempo)

    lienzo = detalles_ramas.camara(cuarto, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)

    fase = (tiempo % 0.8) / 0.8
    capa = pygame.Surface((detalles_ramas.ancho_letras("TAC", 2) + 2, 12), pygame.SRCALPHA)
    detalles_ramas.letras(capa, "TAC", 1, 1, (236, 230, 220, 255), 2)
    capa.set_alpha(int(255 * (1 - fase)))
    lienzo.blit(capa, (560, 60 - int(fase * 10)))

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
