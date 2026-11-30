"""FONDO DEL FINAL DEL CIRCO: FUNCION DE ESTRENO."""

import math

import pygame

import config
from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos import circo_ratones
from interfaz.fondos import detalles_ramas
from interfaz.fondos import fin_partes

CAJA = circo_ratones.CAJA


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA EL ATICO (CON SU ANIMACION) Y ENCIMA LA FUNCION DE ESTRENO."""

    circo_ratones.dibujar(ventana)
    tiempo = pygame.time.get_ticks() / 1000

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)

    # SE APAGA LA LUZ DEL ATICO...
    capa.fill((10, 6, 20, 80))

    # ...Y DOS FOCOS BARREN EL CUARTO HASTA JUNTARSE EN LA CAJA DEL CIRCO
    centro = CAJA.centerx
    for k, lado in enumerate([-1, 1]):
        x = centro + int(math.sin(tiempo * 0.8 + k * 1.5) * 50)
        fin_partes.cono_de_luz(capa, (centro + lado * 160, 0), (x, CAJA.y + 4), 60, (255, 240, 190), 70)

    fin_partes.confeti(capa, tiempo, pygame.Rect(330, 0, 310, 300), 40)
    fin_partes.notas_flotando(capa, tiempo, (CAJA.centerx, CAJA.y - 10), (CAJA.centerx - 60, 40), 5, 0.15)

    # LETRERO DE LUCES: BRAVO
    if math.sin(tiempo * 4) > -0.4:
        detalles_ramas.letras(capa, "BRAVO", min(CAJA.centerx - 30, 560), 96, (255, 220, 120), 3)

    ventana.blit(pygame.transform.scale(capa, (config.ANCHO, config.ALTO)), (0, 0))
