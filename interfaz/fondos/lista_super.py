"""FONDO DIBUJADO CON CODIGO: LA LISTA DEL SUPER CON LA LETRA DE LA MAMA.

Muy de cerca, sobre la silla del pasillo: la bolsa roja de la mama abierta
(la de abrigo_bolsa.py), con las llaves y la cartera adentro. Las manos de
Coraline sostienen la lista del super, escrita con la letra de su mama:
LECHE, PAN, GUANTES VERDES. Coraline se queda mirando la ultima linea mucho
rato. Se usa en cap05_r18.

Lo que se mueve: la hoja tiembla un poquito en las manos, la ultima linea
brilla suave y las llaves reflejan la luz.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, degradado, orillas_oscuras, mostrar
from interfaz.fondos import espejo_pasillo
from interfaz.fondos import abrigo_bolsa
from interfaz.fondos import detalles_ramas

HOJA = pygame.Rect(446, 34, 150, 196)
RENGLONES = ["LECHE", "PAN", "GUANTES VERDES"]
TINTA = (40, 60, 140)
PIEL = (236, 196, 168)

CAPAS = {}


def dibujar_bolsa_abierta(lienzo: pygame.Surface) -> None:

    """LA BOLSA ROJA DE CERCA, ABIERTA, CON LAS LLAVES Y LA CARTERA ASOMANDOSE."""

    bolsa = pygame.Rect(420, 250, 210, 120)
    pygame.draw.rect(lienzo, COLOR_CONTORNO, bolsa.inflate(4, 4), border_radius=16)
    pygame.draw.rect(lienzo, abrigo_bolsa.BOLSA, bolsa, border_radius=14)
    pygame.draw.ellipse(lienzo, (60, 16, 24), (bolsa.x + 12, bolsa.y - 10, bolsa.width - 24, 34))

    # CARTERA CAFE Y LLAVERO
    pygame.draw.rect(lienzo, COLOR_CONTORNO, (bolsa.x + 28, bolsa.y - 16, 60, 30))
    pygame.draw.rect(lienzo, (120, 80, 56), (bolsa.x + 30, bolsa.y - 14, 56, 26))
    pygame.draw.line(lienzo, (150, 110, 80), (bolsa.x + 30, bolsa.y - 4), (bolsa.x + 85, bolsa.y - 4), 2)

    for i, (dx, dy) in enumerate([(120, -20), (134, -16), (128, -26)]):
        pygame.draw.circle(lienzo, (200, 200, 210), (bolsa.x + 118, bolsa.y - 6), 7, 2)
        pygame.draw.line(lienzo, (190, 190, 200), (bolsa.x + 118, bolsa.y - 6), (bolsa.x + dx + 10, bolsa.y + dy), 3)

    pygame.draw.rect(lienzo, (230, 190, 80), (bolsa.centerx - 6, bolsa.y + 8, 12, 8))


def crear_fijo() -> pygame.Surface:

    pared = pygame.Surface((ANCHO, ALTO))
    espejo_pasillo.dibujar_pasillo(pared)
    lienzo = detalles_ramas.camara(pared, 380, 80, 220)
    detalles_ramas.borroso(lienzo, pygame.Rect(0, 0, ANCHO, ALTO), 6)
    detalles_ramas.oscurecer(lienzo, (20, 24, 60, 110))

    dibujar_bolsa_abierta(lienzo)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_hoja(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA HOJITA DE LA LISTA, CON RENGLONES AZULES Y LA LETRA DE LA MAMA, ENTRE LAS MANOS."""

    temblor = int(math.sin(tiempo * 7) * 1)
    hoja = HOJA.move(0, temblor)

    pygame.draw.rect(lienzo, COLOR_CONTORNO, hoja.inflate(4, 4))
    degradado(lienzo, hoja, (250, 248, 236), (232, 228, 210), 5)
    for y in range(hoja.y + 40, hoja.bottom - 10, 34):
        pygame.draw.line(lienzo, (170, 200, 230), (hoja.x + 6, y + 14), (hoja.right - 6, y + 14))
    pygame.draw.line(lienzo, (230, 150, 150), (hoja.x + 18, hoja.y), (hoja.x + 18, hoja.bottom))

    # LA ORILLA DE ARRIBA, ARRANCADA DE UNA LIBRETA
    for x in range(hoja.x, hoja.right, 6):
        pygame.draw.polygon(lienzo, (250, 248, 236), [(x, hoja.y), (x + 3, hoja.y - 3), (x + 6, hoja.y)])

    for i, renglon in enumerate(RENGLONES):
        y = hoja.y + 34 + i * 34
        escala = 2
        if i == len(RENGLONES) - 1:
            # LA ULTIMA LINEA EN DOS RENGLONES (NO CABE) Y CON UN BRILLITO SUAVE
            fuerza = int(30 + math.sin(tiempo * 1.5) * 20)
            detalles_ramas.luz(lienzo, (hoja.centerx, y + 18), 60, (255, 250, 200), fuerza)
            detalles_ramas.letras(lienzo, "GUANTES", hoja.x + 26, y, TINTA, escala)
            detalles_ramas.letras(lienzo, "VERDES", hoja.x + 26, y + 20, (40, 120, 70), escala)
        else:
            detalles_ramas.letras(lienzo, renglon, hoja.x + 26, y, TINTA, escala)

    # LAS MANOS DE CORALINE DETENIENDO LA HOJA DE LOS DOS LADOS
    for x in (hoja.x - 6, hoja.right - 14):
        pygame.draw.rect(lienzo, COLOR_CONTORNO, (x - 1, hoja.bottom - 48, 22, 34), border_radius=8)
        pygame.draw.rect(lienzo, PIEL, (x, hoja.bottom - 47, 20, 32), border_radius=7)
        pygame.draw.rect(lienzo, (232, 190, 52), (x - 2, hoja.bottom - 16, 24, 30))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_hoja(lienzo, tiempo)

    if (tiempo * 0.4) % 1 < 0.15:
        detalles_ramas.luz(lienzo, (546, 244), 12, (255, 255, 255), 90)

    mostrar(ventana, lienzo)
