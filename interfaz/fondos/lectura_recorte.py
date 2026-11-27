"""FONDO DIBUJADO CON CODIGO: CORALINE LES LEE EL RECORTE EN VOZ ALTA.

La sala de las vecinas (sala_actrices.py). Coraline esta en medio del tapete
con un recorte de periodico en las manos y lee en voz alta. La señorita
Spink aplaude y la señorita Forcible se seca una lagrimita con su pañuelo;
de las dos salen corazoncitos. Por un rato, Coraline casi olvida que esta
sola. Se usa en cap05_r10.

Lo que se mueve: el globo de Coraline con renglones que se van escribiendo,
los aplausos, la lagrimita y los corazones que suben.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, orillas_oscuras, mostrar
from interfaz.fondos import sala_actrices
from interfaz.fondos import recortes_vecinas
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = sala_actrices.Y_PISO
X_SPINK = 448
X_CORALINE = 526
X_FORCIBLE = 604

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    sala_actrices.dibujar_sala(lienzo)

    for x, y, ancho, alto in recortes_vecinas.RECORTES_PISO:
        recortes_vecinas.dibujar_recorte(lienzo, x, y, ancho, alto)

    capa = capa_vacia()
    personajes.dibujar_spink(capa, X_SPINK, "normal")
    pegar_con_contorno(lienzo, capa)

    capa = capa_vacia()
    personajes.dibujar_forcible(capa, X_FORCIBLE, "normal", False)
    pegar_con_contorno(lienzo, capa)

    sala_actrices.dibujar_coraline(lienzo, X_CORALINE, True)

    # EL RECORTE EN LAS MANOS DE CORALINE
    recortes_vecinas.dibujar_recorte(lienzo, X_CORALINE - 2, Y_PISO - 46, 18, 14)

    sala_actrices.dibujar_luces(lienzo)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_lectura(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GLOBO DE CORALINE CON RENGLONES QUE SE VAN LLENANDO, COMO SI LEYERA."""

    rect = pygame.Rect(X_CORALINE - 18, Y_PISO - 148, 58, 30)
    detalles_ramas.burbuja(lienzo, rect, (X_CORALINE + 4, Y_PISO - 96))

    avance = (tiempo * 0.5) % 1

    for i in range(3):
        largo = int(min(max(avance * 3 - i, 0), 1) * (40 - i * 8))
        if largo > 0:
            pygame.draw.line(lienzo, detalles_ramas.COLOR_TINTA, (rect.x + 8, rect.y + 8 + i * 7),
                             (rect.x + 8 + largo, rect.y + 8 + i * 7), 2)


def dibujar_publico(lienzo: pygame.Surface, tiempo: float) -> None:

    """SPINK APLAUDE, FORCIBLE SE SECA LA LAGRIMITA Y SALEN CORAZONES DE LAS DOS."""

    detalles_ramas.aplauso(lienzo, X_SPINK + 6, Y_PISO - 96, tiempo, 0, (255, 220, 180))

    # PAÑUELO BLANCO Y LAGRIMITA
    x, y = X_FORCIBLE - 8, Y_PISO - 150
    pygame.draw.rect(lienzo, (246, 244, 240), (x - 4, y + int(math.sin(tiempo * 3) * 2), 8, 6))
    caida = (tiempo * 0.8) % 1
    pygame.draw.circle(lienzo, (150, 200, 240), (x + 8, y + int(caida * 20)), 2)

    for i in range(4):
        fase = (tiempo * 0.4 + i / 4) % 1
        quien = X_SPINK if i % 2 == 0 else X_FORCIBLE
        hx = quien - 10 + int(math.sin(tiempo * 2 + i) * 6)
        hy = Y_PISO - 150 - int(fase * 60)
        if fase < 0.85:
            detalles_ramas.corazon(lienzo, hx, hy, (230, 90, 120), 1)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    personajes.dibujar_ojos_spink(lienzo, X_SPINK, tiempo, False)
    personajes.dibujar_ojos_forcible(lienzo, X_FORCIBLE, tiempo, "normal", False)
    personajes.dibujar_perro(lienzo, 476, Y_PISO + 26, tiempo, 0)
    dibujar_publico(lienzo, tiempo)
    dibujar_lectura(lienzo, tiempo)

    mostrar(ventana, lienzo)
