"""FONDO DIBUJADO CON CODIGO: LA OTRA MADRE ADIVINA TODO ANTES DE TIEMPO.

El pasillo lila del espejo (espejo_otra_madre.py). Coraline empieza una
adivinanza (su globo tiene un "?" y un renglon a medio escribir), pero la
otra madre ya contesto: su globo tiene un foquito prendido y una palomita
verde, y se rie ("JA JA"). Coraline pierde la paciencia: le sale una venita
de enojo. Se usa en cap06_r16.

Lo que se mueve: el renglon de Coraline se escribe y se corta, la palomita
aparece antes de tiempo, la risa sube y la venita late.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import espejo_otra_madre
from interfaz.fondos import sala_actrices
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = espejo_otra_madre.Y_PISO
X_CORALINE = 470
X_MADRE = 560
GLOBO_CORALINE = pygame.Rect(418, 150, 56, 28)
GLOBO_MADRE = pygame.Rect(488, 60, 48, 34)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    espejo_otra_madre.dibujar_pasillo(lienzo)
    espejo_otra_madre.dibujar_marco(lienzo)
    espejo_otra_madre.dibujar_vidrio(lienzo)

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "normal")
    pegar_con_contorno(lienzo, capa)

    sala_actrices.dibujar_coraline(lienzo, X_CORALINE, True)

    brillo(lienzo, (538, 106), 70, (255, 220, 170), 50)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_globos(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GLOBO A MEDIAS DE CORALINE Y LA RESPUESTA DE LA OTRA MADRE, QUE SALE ANTES."""

    fase = tiempo % 5

    detalles_ramas.burbuja(lienzo, GLOBO_CORALINE, (X_CORALINE + 2, Y_PISO - 96))
    detalles_ramas.letras(lienzo, "?", GLOBO_CORALINE.x + 6, GLOBO_CORALINE.y + 7, detalles_ramas.COLOR_TINTA, 3)
    largo = int(min(fase / 1.2, 1) * 26)
    pygame.draw.line(lienzo, detalles_ramas.COLOR_TINTA, (GLOBO_CORALINE.x + 20, GLOBO_CORALINE.y + 14),
                     (GLOBO_CORALINE.x + 20 + largo, GLOBO_CORALINE.y + 14), 2)

    if fase < 0.6:
        return

    detalles_ramas.burbuja(lienzo, GLOBO_MADRE, (X_MADRE - 8, 136))
    cx, cy = GLOBO_MADRE.x + 14, GLOBO_MADRE.centery
    detalles_ramas.luz(lienzo, (cx, cy), 12, (255, 240, 160), 80)
    pygame.draw.circle(lienzo, (255, 230, 120), (cx, cy - 2), 6)
    pygame.draw.rect(lienzo, (150, 150, 160), (cx - 3, cy + 4, 6, 4))
    pygame.draw.lines(lienzo, (60, 170, 90), False, [(cx + 14, cy), (cx + 19, cy + 6), (cx + 28, cy - 7)], 3)


def dibujar_risa(lienzo: pygame.Surface, tiempo: float) -> None:

    """"JA JA" QUE SUBE DESDE LA OTRA MADRE Y SE BORRA."""

    fase = (tiempo * 0.6) % 1
    capa = pygame.Surface((40, 12), pygame.SRCALPHA)
    detalles_ramas.letras(capa, "JA JA", 1, 1, (250, 220, 236, 255), 2)
    capa.set_alpha(int(255 * (1 - fase)))
    lienzo.blit(capa, (X_MADRE + 14, 120 - int(fase * 20)))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)
    dibujar_globos(lienzo, tiempo)
    dibujar_risa(lienzo, tiempo)

    if math.sin(tiempo * 5) > -0.3:
        detalles_ramas.marca_enojo(lienzo, X_CORALINE - 14, Y_PISO - 90)

    mostrar(ventana, lienzo)
