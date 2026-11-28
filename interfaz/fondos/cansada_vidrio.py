"""FONDO DIBUJADO CON CODIGO: CORALINE SE DEJA CAER, CANSADA DE GOLPEAR.

El hueco de hueco_espejo.py visto de cerca (al doble). Coraline sentada en
el piso con la espalda contra el vidrio, jadeando. Enfrente, el fantasma mas
pequeno espera, paciente, y le pregunta "¿YA?". Se usa en cap07_r08.

Lo que se mueve: el aliento que se ve en el frio, la gotita de cansancio, el
fantasma que flota y su globo; Coraline asiente (rayitas sobre la cabeza).
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = hueco_espejo.Y_PISO
X_CORALINE = 504
BOCA = (X_CORALINE - 22, Y_PISO - 46)
FANTASMA = (452, 196)
ACERCAMIENTO = (260, 135)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    hueco_espejo.dibujar_hueco(lienzo, 0.9)
    hueco_espejo.luz_del_vidrio(lienzo)

    # LA LUZ PALIDA DEL FANTASMA EN EL PISO, DELANTE DE ELLA
    detalles_ramas.luz(lienzo, (FANTASMA[0], Y_PISO - 20), 36, (190, 206, 246), 30)

    partes_ramas.coraline_sentada(lienzo, X_CORALINE, Y_PISO, False, False)

    # NUDILLOS ROJOS DE TANTO GOLPEAR, SOBRE EL GUANTE
    pygame.draw.rect(lienzo, (214, 96, 96), (X_CORALINE - 20, Y_PISO - 26, 2, 1))
    pygame.draw.rect(lienzo, (214, 96, 96), (X_CORALINE - 17, Y_PISO - 27, 2, 1))

    return lienzo


def dibujar_asiente(lienzo: pygame.Surface, tiempo: float) -> None:

    """DOS RAYITAS CHUECAS ARRIBA DE LA CABEZA, COMO DE "SI, YA", DESPUES DE QUE SALE EL GLOBO."""

    fase = tiempo % 5

    if 3.4 < fase < 4.6:
        color = (230, 220, 200)
        x = X_CORALINE - 6
        y = Y_PISO - 84
        pygame.draw.line(lienzo, color, (x - 4, y), (x - 6, y - 5))
        pygame.draw.line(lienzo, color, (x + 4, y), (x + 6, y - 5))
        pygame.draw.line(lienzo, color, (x, y - 1), (x, y - 7))


def dibujar_pregunta(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GLOBO "¿YA?" DEL FANTASMA (DE 1.5 A 4.5 SEGUNDOS DE CADA 5)."""

    fase = tiempo % 5

    if 1.5 < fase < 4.5:
        boca = (FANTASMA[0] + 6, FANTASMA[1] + 46)
        partes_ramas.globo_con_letras(lienzo, (476, 190), "¿YA?", boca)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    hueco_espejo.dibujar_fantasma(lienzo, "pequeno", FANTASMA[0], FANTASMA[1], tiempo, 150)
    partes_ramas.vaho(lienzo, BOCA, tiempo, False)
    partes_ramas.vaho(lienzo, BOCA, tiempo + 1.2, False)
    detalles_ramas.gotita(lienzo, X_CORALINE + 8, Y_PISO - 76)
    dibujar_pregunta(lienzo, tiempo)
    dibujar_asiente(lienzo, tiempo)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
