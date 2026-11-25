"""FONDO DIBUJADO CON CODIGO: EL ANCIANO DE ARRIBA SACA A CORALINE DEL POZO.

El mismo prado nublado de pozo_borde.py. Coraline ya esta sentada en el
pasto, a salvo, y el anciano de los ratones (el de atico_ratones.py) esta
parado junto al pozo con las manos en la cintura, recuperando el aire. Se usa
en cap01_r12.

El anciano se dibuja con las partes de atico_ratones.py en una capa aparte y
se baja al piso del prado, porque esas partes tienen la altura del atico.

Lo que se mueve: el anciano jadea (le salen bocanadas de aire y se le
mueve el bigote), parpadea, y la hierba se mece.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import orillas_oscuras, mostrar
from interfaz.fondos import jardin_pozo
from interfaz.fondos import atico_ratones
from interfaz.fondos import escalera_otra

Y_PISO = jardin_pozo.Y_PISO
POZO = (604, 290)
ANCHO_POZO = 76
X_ANCIANO = atico_ratones.X_ANCIANO
BAJAR_ANCIANO = Y_PISO + 12 - atico_ratones.Y_PISO      # cuanto se mueve para que pise el prado
X_CORALINE = 462
BOCA_ANCIANO = (X_ANCIANO + 2, 114 + BAJAR_ANCIANO)

CAPAS = {}


def dibujar_brazos(capa: pygame.Surface, x: int) -> None:

    """LAS DOS MANOS EN LA CINTURA (FORMAN DOS TRIANGULOS), CON MUNEQUERAS."""

    for lado in [-1, 1]:

        color = atico_ratones.COLOR_PIEL if lado < 0 else atico_ratones.COLOR_PIEL_SOMBRA

        atico_ratones.linea_con_contorno(capa, color, (x + lado * 22, 142), (x + lado * 44, 172), 7)
        atico_ratones.linea_con_contorno(capa, color, (x + lado * 44, 172), (x + lado * 30, 196), 7)

        pygame.draw.rect(capa, atico_ratones.COLOR_MUNEQUERA, (x + lado * 37 - 4, 184, 8, 6))


def crear_anciano(tiempo: float) -> pygame.Surface:

    """EL ANCIANO EN UNA CAPA DEL TAMANO DEL LIENZO, CON LA ALTURA DEL ATICO."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)

    atico_ratones.dibujar_piernas_anciano(capa, X_ANCIANO)
    atico_ratones.dibujar_cuerpo_anciano(capa, X_ANCIANO)
    dibujar_brazos(capa, X_ANCIANO)
    atico_ratones.dibujar_cabeza_anciano(capa, X_ANCIANO)
    atico_ratones.dibujar_ojos_anciano(capa, tiempo)

    return capa


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    jardin_pozo.dibujar_cielo(lienzo, "tarde")
    jardin_pozo.dibujar_prado(lienzo, "tarde")

    nublado = pygame.Surface((ANCHO, Y_PISO - 60), pygame.SRCALPHA)
    nublado.fill((110, 116, 130, 90))
    lienzo.blit(nublado, (0, 0))

    jardin_pozo.dibujar_pozo(lienzo, POZO, ANCHO_POZO, "abierto")

    # SOMBRA DEL ANCIANO EN EL PASTO
    sombra = pygame.Surface((60, 8), pygame.SRCALPHA)
    pygame.draw.ellipse(sombra, (0, 0, 0, 100), sombra.get_rect())
    lienzo.blit(sombra, (X_ANCIANO - 30, Y_PISO + 8))

    escalera_otra.dibujar_coraline_sentada(lienzo, X_CORALINE, Y_PISO + 14, False)

    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_bocanadas(lienzo: pygame.Surface, tiempo: float) -> None:

    """NUBECITAS DE AIRE QUE LE SALEN AL ANCIANO DOS VECES POR SEGUNDO (ESTA JADEANDO)."""

    for k in range(2):

        fase = (tiempo * 2 + k * 0.5) % 1
        x = BOCA_ANCIANO[0] - 8 - int(fase * 18)
        y = BOCA_ANCIANO[1] - int(fase * 6)
        radio = 2 + int(fase * 3)
        color = (236, 240, 244) if fase < 0.5 else (196, 204, 214)

        pygame.draw.circle(lienzo, color, (x, y), radio, 1)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    # EL ANCIANO SUBE Y BAJA UN PIXEL AL RESPIRAR RAPIDO
    respira = 1 if math.sin(tiempo * 12) > 0 else 0
    lienzo.blit(crear_anciano(tiempo), (0, BAJAR_ANCIANO + respira))

    dibujar_bocanadas(lienzo, tiempo)
    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 420, 640, Y_PISO + 30)

    mostrar(ventana, lienzo)
