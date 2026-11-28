"""FONDO DIBUJADO CON CODIGO: "ESOS INGRATOS". LOS BOTONES SE OSCURECEN.

La cocina del desayuno (cocina_ramas.py). Coraline le dijo que conocio a los
fantasmas. La cocina se oscurece alrededor de la otra madre, sus botones se
apagan y brillan rojos, y le sale una venita de enojo; murmura "ESOS
INGRATOS". Luego se arregla el pelo, todo vuelve a la luz y le ofrece pan
tostado. Se usa en cap08_r07.

Lo que se mueve (ciclo de 8 s): la sombra que crece, el brillo rojo de los
botones, la venita que late; despues la luz regresa y sale el globo con el
pan tostado.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import sala_actrices
from interfaz.fondos import desayuno_otra_madre
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import cocina_ramas

CAPAS = {}


def sombra_enojo(fuerza: float) -> pygame.Surface:

    """TODO SE OSCURECE MENOS UN CIRCULO ALREDEDOR DE SU CARA, QUE QUEDA EN LUZ ROJIZA."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    capa.fill((20, 6, 16, int(150 * fuerza)))
    pygame.draw.circle(capa, (60, 0, 10, int(60 * fuerza)), (cocina_ramas.X_MADRE, 150), 34)

    return capa


def dibujar_tostada(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.rect(capa, (210, 150, 80), (x - 7, y - 5, 14, 11), border_radius=3)
    pygame.draw.rect(capa, (240, 200, 130), (x - 5, y - 3, 10, 7))
    pygame.draw.rect(capa, (250, 236, 150), (x - 2, y - 1, 4, 2))
    pegar_con_contorno(lienzo, capa)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = cocina_ramas.crear_base("normal")

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 8

    lienzo = CAPAS["fijo"].copy()
    chocolate = desayuno_otra_madre.CHOCOLATE
    sala_actrices.dibujar_vapor(lienzo, chocolate[0], chocolate[1] - 10, tiempo)
    cocina_ramas.botones(lienzo, tiempo)

    if fase < 5:
        fuerza = min(1.0, fase / 1.2)
        lienzo.blit(sombra_enojo(fuerza), (0, 0))

        # LOS BOTONES SE OSCURECEN Y BRILLAN ROJO, COMO BRASAS
        for x, y in cocina_ramas.OJOS_MADRE:
            pygame.draw.circle(lienzo, (16, 6, 8), (x, y), 4)
            latido = int((math.sin(tiempo * 6) + 1) * 60)
            pygame.draw.circle(lienzo, (120 + latido, 20, 30), (x, y), 2)

        if math.sin(tiempo * 5) > -0.3:
            detalles_ramas.marca_enojo(lienzo, cocina_ramas.X_MADRE + 14, 132)

        if fase > 1.4:
            partes_ramas.globo_con_letras(lienzo, (530, 106), "ESOS INGRATOS", cocina_ramas.BOCA_MADRE,
                                          True, (60, 30, 40), (240, 200, 200), 2)
    else:
        # SE ARREGLA EL PELO Y SONRIE: "¿MAS PAN TOSTADO?"
        cocina_ramas.globo_dibujo(lienzo, (540, 104), 22, 18, dibujar_tostada)
        detalles_ramas.lineas_movimiento(lienzo, cocina_ramas.X_MADRE + 16, 120, 12, False, (240, 230, 220))

    mostrar(ventana, lienzo)
