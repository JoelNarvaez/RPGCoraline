"""FONDO DIBUJADO CON CODIGO: "ERA BROMA". LA OTRA MADRE LA MIRA UN LARGO RATO.

La cara de la otra madre muy de cerca, frente a la chimenea grande de
bola_nieve.py: los botones enormes no se mueven, la mira y la mira sin
saber si creerle (puntos suspensivos en un globo). Cada tanto la sonrisa
vuelve y, en su mano, aparece la llave negra que brilla. En un recuadro,
Coraline le sonrie igualito, muy quieta. Se usa con "espejo" en cap11_r10,
asi que no lleva letras.

Lo que se mueve (ciclo de 6 s): los puntos suspensivos, los botones con su
brillo, la sonrisa que se aplana y vuelve, la llave que sale y se mece, y el fuego.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, mezclar, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import bola_nieve
from interfaz.fondos import madre_delante
from interfaz.fondos import salon_otro_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

X_MADRE = 320                                   # se dibuja aparte, en una capa, y se agranda
CARA = pygame.Rect(X_MADRE - 26, 112, 52, 80)   # el pedazo de la otra madre que se ve de cerca
FACTOR = 3
X_CARA = 472                                    # donde queda la cara agrandada en la pantalla
Y_CARA = 26

X_CORALINE = 300
CARA_CORALINE = pygame.Rect(X_CORALINE - 19, 300 - 92, 38, 36)

CICLO = 6.0
SONRIE = 3.4                                     # a partir de aqui sonrie y saca la llave

CAPAS = {}


def crear_cara() -> pygame.Surface:

    def dibujo(capa: pygame.Surface) -> None:
        personajes.dibujar_otra_madre(capa, X_MADRE, "normal")

    return salon_otro_ramas.cara_de_cerca(dibujo, CARA, FACTOR)


def crear_coraline() -> pygame.Surface:

    def dibujo(capa: pygame.Surface) -> None:
        personajes.dibujar_coraline_chica(capa, X_CORALINE, 300, True)

    return salon_otro_ramas.cara_de_cerca(dibujo, CARA_CORALINE, 2)


def en_cara(punto: tuple) -> tuple:

    """DONDE QUEDA UN PUNTO DEL PERSONAJE ORIGINAL EN LA CARA AGRANDADA."""

    return (X_CARA + (punto[0] - CARA.x) * FACTOR, Y_CARA + (punto[1] - CARA.y) * FACTOR)


def dibujar_botones(lienzo: pygame.Surface, tiempo: float) -> None:

    """LOS BOTONES ENORMES: NEGROS, CON SUS CUATRO AGUJEROS, LA X DE HILO Y UN BRILLO QUE PASA."""

    for ojo in personajes.ojos_otra_madre(X_MADRE):
        x, y = en_cara(ojo)
        pygame.draw.circle(lienzo, COLOR_CONTORNO, (x, y), 15)
        pygame.draw.circle(lienzo, (40, 28, 26), (x, y), 13)
        pygame.draw.circle(lienzo, (70, 50, 44), (x, y), 9, 2)
        for dx, dy in [(-3, -3), (3, -3), (-3, 3), (3, 3)]:
            pygame.draw.circle(lienzo, (14, 10, 12), (x + dx, y + dy), 2)
        pygame.draw.line(lienzo, (150, 130, 120), (x - 3, y - 3), (x + 3, y + 3), 2)
        pygame.draw.line(lienzo, (150, 130, 120), (x + 3, y - 3), (x - 3, y + 3), 2)
        pygame.draw.rect(lienzo, (200, 180, 170), (x - 8, y - 9, 3, 2))
        if (tiempo % 3) < 0.25:
            pygame.draw.line(lienzo, (255, 250, 240), (x - 10, y + 4), (x + 4, y - 10), 2)


def dibujar_boca(lienzo: pygame.Surface, fase: float) -> None:

    """MIENTRAS DUDA, LA SONRISA SE APLANA (SE TAPAN LAS COMISURAS); AL CREERLE, VUELVE Y SE ESTIRA."""

    if fase < SONRIE:
        for x in (X_MADRE - 4, X_MADRE + 4):
            cx, cy = en_cara((x, 154))
            pygame.draw.rect(lienzo, personajes.OTRA_PIEL, (cx, cy, FACTOR, FACTOR))
        return

    # LA SONRISA SE ESTIRA UN PIXEL MAS DE CADA LADO
    for x, y in [(X_MADRE - 5, 153), (X_MADRE + 5, 153)]:
        cx, cy = en_cara((x, y))
        pygame.draw.rect(lienzo, personajes.OTRA_ROJO, (cx, cy, FACTOR, FACTOR))


def dibujar_puntos(lienzo: pygame.Surface, fase: float) -> None:

    """UN GLOBO CON PUNTOS SUSPENSIVOS QUE APARECEN UNO A UNO MIENTRAS DUDA."""

    if fase > SONRIE:
        return
    rect = pygame.Rect(X_CARA - 56, 8, 52, 24)
    detalles_ramas.burbuja(lienzo, rect, (rect.right + 14, rect.bottom + 18))
    for i in range(min(3, int(fase / 0.8) + 1)):
        pygame.draw.rect(lienzo, detalles_ramas.COLOR_TINTA, (rect.x + 14 + i * 12, rect.centery - 2, 5, 5))


def dibujar_llave(lienzo: pygame.Surface, fase: float, tiempo: float) -> None:

    """LA LLAVE NEGRA SUBE DESDE ABAJO, COLGANDO DE SUS DEDOS, Y SE MECE."""

    if fase < SONRIE + 0.3:
        return
    sube = min(1.0, (fase - SONRIE - 0.3) / 0.6)
    mano = (X_CARA - 8, ALTO + 40 - int(sube * 196))
    mece = math.sin(tiempo * 2.4) * 0.3
    punta = (mano[0] + int(math.sin(mece) * 54), mano[1] + int(math.cos(mece) * 54))

    for color, grueso in [((150, 140, 160), 9), ((24, 20, 28), 5)]:
        pygame.draw.line(lienzo, color, mano, punta, grueso)
        pygame.draw.circle(lienzo, color, mano, 10, grueso - 3)
        pygame.draw.line(lienzo, color, punta, (punta[0] + 10, punta[1]), grueso)
        pygame.draw.line(lienzo, color, (punta[0], punta[1] - 10), (punta[0] + 9, punta[1] - 10), grueso - 2)

    # LOS DEDOS QUE LA SOSTIENEN
    for i in range(3):
        pygame.draw.line(lienzo, salon_otro_ramas.PIEL, (mano[0] - 16 + i * 6, mano[1] + 20), (mano[0] - 6 + i * 6, mano[1] - 4), 5)
        pygame.draw.circle(lienzo, salon_otro_ramas.UNAS, (mano[0] - 6 + i * 6, mano[1] - 4), 3)

    if (tiempo % 2) < 0.3:
        detalles_ramas.luz(lienzo, (punta[0], punta[1] - 10), 18, (255, 240, 210), 120)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = madre_delante.crear_fijo()
        CAPAS["cara"] = crear_cara()
        CAPAS["coraline"] = crear_coraline()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % CICLO

    lienzo = CAPAS["fijo"].copy()
    bola_nieve.dibujar_fuego(lienzo, tiempo)
    detalles_ramas.oscurecer(lienzo, (20, 8, 14, 110))

    lienzo.blit(CAPAS["cara"], (X_CARA, Y_CARA))
    dibujar_botones(lienzo, tiempo)
    dibujar_boca(lienzo, fase)
    dibujar_puntos(lienzo, fase)
    dibujar_llave(lienzo, fase, tiempo)

    # CORALINE, EN UN RECUADRO, SONRIENDO SIN MOVERSE
    salon_otro_ramas.recuadro(lienzo, CAPAS["coraline"], 560, 246, (70, 30, 40))

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
