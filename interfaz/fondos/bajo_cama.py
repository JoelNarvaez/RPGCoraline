"""FONDO DIBUJADO CON CODIGO: LA MANO HUYE DEBAJO DE LA CAMA. LOS PAPAS LLEGAN CORRIENDO.

El cuarto de Coraline de noche (valentia_gato.py). Coraline se levanto de
un brinco y esta parada junto a la cama. La mano de la otra madre se mete
rapidisimo debajo de la cama (rayas de velocidad y "TIC TIC" de unas) y
solo se alcanza a ver la punta de un dedo con su una roja. Por la puerta
entra la luz del pasillo y en la pared se ven las sombras largas de los
papas que llegan corriendo. Se usa en cap12_r05.

Lo que se mueve (ciclo de 4 s): la mano que cruza y se esconde, el dedito
que se asoma desde lo oscuro, las sombras de los papas que crecen y la luz
del pasillo.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import valentia_gato
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = valentia_gato.Y_PISO
X_CORALINE = 486
DEBAJO = pygame.Rect(530, Y_PISO - 20, 110, 20)      # lo oscuro debajo de la cama
CICLO = 4.0

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = casa_ramas.cuarto_noche()
    pygame.draw.rect(lienzo, (8, 8, 16), DEBAJO)

    # LA LUZ DEL PASILLO ENTRA POR LA IZQUIERDA (LA PUERTA ESTA FUERA DE CUADRO)
    luz = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(luz, (255, 210, 140, 46), [(0, 60), (0, ALTO), (360, ALTO), (300, Y_PISO), (90, 60)])
    lienzo.blit(luz, (0, 0))

    detalles_ramas.dibujar_sprite(lienzo, detalles_ramas.sprite_pijama(True), X_CORALINE, Y_PISO + 4)
    return lienzo


def dibujar_sombras(lienzo: pygame.Surface, fase: float) -> None:

    """LAS SOMBRAS DE LOS PAPAS EN LA PARED: ALARGADAS Y CRECIENDO, COMO SI LLEGARAN CORRIENDO."""

    crece = min(1.0, fase / 2.0)
    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    for x, alto in [(300 + int(crece * 60), 150), (360 + int(crece * 60), 170)]:
        alto = int(alto * (0.7 + crece * 0.3))
        pygame.draw.ellipse(capa, (0, 0, 10, 110), (x - 9, Y_PISO - alto, 18, 22))
        pygame.draw.rect(capa, (0, 0, 10, 110), (x - 11, Y_PISO - alto + 18, 22, alto - 18), border_radius=6)
    lienzo.blit(capa, (0, 0))


def dibujar_mano(lienzo: pygame.Surface, fase: float, tiempo: float) -> None:

    """LA MANO CRUZA EL PISO HACIA LA CAMA Y DESAPARECE EN LO OSCURO; LUEGO SE ASOMA UN DEDO."""

    if fase < 1.2:
        avance = fase / 1.2
        x = int(420 + avance * 150)
        personajes.dibujar_mano_otra_madre(lienzo, x, Y_PISO + 16, True, tiempo * 2, 2)
        detalles_ramas.lineas_movimiento(lienzo, x - 40, Y_PISO + 2, 16, False, (220, 220, 236))
        for k in range(2):
            detalles_ramas.letras(lienzo, "TIC", x - 30 - k * 22, Y_PISO + 24 + k * 6, (220, 220, 236))
    else:
        asoma = int(min(1.0, (fase - 1.6) / 0.6) * 8) if fase > 1.6 else 0
        if asoma > 0:
            pygame.draw.rect(lienzo, personajes.MANO_HUESO, (DEBAJO.x - asoma, Y_PISO - 5, asoma, 3))
            pygame.draw.rect(lienzo, personajes.MANO_UNAS, (DEBAJO.x - asoma - 2, Y_PISO - 5, 3, 3))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % CICLO
    lienzo = CAPAS["fijo"].copy()

    dibujar_sombras(lienzo, fase)
    dibujar_mano(lienzo, fase, tiempo)
    detalles_ramas.marca_sorpresa(lienzo, X_CORALINE, Y_PISO - 88)

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
