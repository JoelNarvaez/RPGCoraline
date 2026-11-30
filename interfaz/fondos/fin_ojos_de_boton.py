"""FONDO DEL FINAL MALO: LA HIJA PERFECTA."""

import math

import pygame

import config
from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos import otra_cocina
from interfaz.fondos import personajes
from interfaz.fondos import fin_partes

OJO_CORALINE = (otra_cocina.X_CORALINE + 8, 227)
VENTANA = pygame.Rect(424, 72, 48, 62)
CARRETE = (522, 236)


def dibujar_carrete(capa: pygame.Surface) -> None:

    """EL CARRETE DE HILO NEGRO Y LA AGUJA, OLVIDADOS EN LA MESA."""

    x, y = CARRETE
    pygame.draw.rect(capa, (200, 170, 120), (x - 4, y - 7, 8, 2))
    pygame.draw.rect(capa, (30, 26, 34), (x - 3, y - 5, 6, 5))
    pygame.draw.rect(capa, (200, 170, 120), (x - 4, y, 8, 2))
    pygame.draw.line(capa, (210, 214, 224), (x + 7, y + 1), (x + 15, y - 3))
    pygame.draw.line(capa, (30, 26, 34), (x + 3, y - 3), (x + 15, y - 3))


def dibujar_caras(capa: pygame.Surface, tiempo: float) -> None:

    """LAS CARAS PALIDAS DE SUS PAPAS DE VERDAD, DEL OTRO LADO DE LA VENTANA."""

    alfa = int(max(0.0, math.sin(tiempo * 0.6)) * 150)
    if alfa == 0:
        return
    for dx in [14, 34]:
        cx, cy = VENTANA.x + dx, VENTANA.y + 34
        pygame.draw.ellipse(capa, (220, 228, 244, alfa), (cx - 7, cy - 9, 14, 18))
        pygame.draw.rect(capa, (40, 40, 60, alfa), (cx - 4, cy - 3, 2, 2))
        pygame.draw.rect(capa, (40, 40, 60, alfa), (cx + 2, cy - 3, 2, 2))
        pygame.draw.line(capa, (90, 90, 120, alfa), (cx - 2, cy + 4), (cx + 2, cy + 4))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA COCINA (CON SU ANIMACION) Y ENCIMA LO QUE CAMBIO EN ESTE FINAL."""

    otra_cocina.dibujar(ventana)
    tiempo = pygame.time.get_ticks() / 1000

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    latido = (math.sin(tiempo * 2.2) + 1) / 2
    fin_partes.velo(capa, (120, 10, 30, 30 + int(latido * 30)))
    dibujar_caras(capa, tiempo)
    dibujar_carrete(capa)
    personajes.dibujar_botones(capa, [OJO_CORALINE], tiempo, True)

    ventana.blit(pygame.transform.scale(capa, (config.ANCHO, config.ALTO)), (0, 0))
