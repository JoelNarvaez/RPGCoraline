"""FONDO DIBUJADO CON CODIGO: "VE A DORMIR. MAÑANA ESTARAS DE MEJOR HUMOR".

El pasillo lila de la otra casa (la pared de despedida_otros.py). La otra
madre tiene una sonrisa enorme, todavia mas grande que antes, y apunta hacia
la puerta del otro cuarto, que se esta abriendo sola: sale luz tibia y unas
estrellitas del papel tapiz. Coraline voltea hacia la puerta. Se usa en
cap05_r19.

Lo que se mueve: la puerta se abre despacio y se vuelve a entornar (ciclo de
6 s), la luz que sale de ella, las chispitas y los botones de la otra madre.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mezclar, degradado, orillas_oscuras, mostrar
from interfaz.fondos import despedida_otros
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = despedida_otros.Y_PISO
PUERTA = pygame.Rect(574, 120, 50, Y_PISO - 120)
X_MADRE = 452
X_CORALINE = 522

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    # LA PARED LILA Y EL PISO DE LA ENTRADA, SIN LA PUERTA DEL JARDIN
    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_PISO), (90, 60, 96), despedida_otros.COLOR_PARED, 14)
    for x in range(420, ANCHO, 50):
        pygame.draw.rect(lienzo, mezclar(despedida_otros.COLOR_PARED, (255, 255, 255), 0.15), (x, 60, 40, 140), 1)
    pygame.draw.rect(lienzo, (110, 76, 110), (0, 220, ANCHO, 4))
    degradado(lienzo, pygame.Rect(0, Y_PISO, ANCHO, ALTO - Y_PISO), (110, 74, 54), (60, 40, 30), 4)
    for x in range(0, ANCHO, 24):
        pygame.draw.line(lienzo, (80, 52, 40), (x, Y_PISO), (x - 8, ALTO))

    # EL HUECO DE LA PUERTA DEL OTRO CUARTO: AZUL CON ESTRELLITAS Y LUZ TIBIA
    pygame.draw.rect(lienzo, (70, 44, 40), PUERTA.inflate(8, 6).move(0, -3))
    degradado(lienzo, PUERTA, (80, 100, 170), (60, 76, 140), 5)
    for y in range(PUERTA.y + 10, PUERTA.bottom - 10, 22):
        for x in range(PUERTA.x + 8, PUERTA.right - 4, 18):
            pygame.draw.line(lienzo, (240, 210, 110), (x - 2, y), (x + 2, y))
            pygame.draw.line(lienzo, (240, 210, 110), (x, y - 2), (x, y + 2))

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "brazos_abiertos")
    pegar_con_contorno(lienzo, capa)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_puerta(lienzo: pygame.Surface, tiempo: float) -> float:

    """LA HOJA DE LA PUERTA GIRA SOLA HACIA AFUERA. REGRESA QUE TAN ABIERTA ESTA (0 A 1)."""

    abierta = (1 - math.cos((tiempo % 6) / 6 * math.pi * 2)) / 2
    ancho = max(int(PUERTA.width * (1 - abierta)), 4)

    luz = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(luz, (255, 220, 160, int(70 * abierta)),
                        [(PUERTA.x, Y_PISO), (PUERTA.right, Y_PISO), (PUERTA.right - 20, ALTO), (PUERTA.x - 70, ALTO)])
    lienzo.blit(luz, (0, 0))

    hoja = pygame.Rect(PUERTA.x, PUERTA.y, ancho, PUERTA.height)
    pygame.draw.rect(lienzo, (120, 70, 90), hoja)
    pygame.draw.rect(lienzo, detalles_ramas.COLOR_CONTORNO, hoja, 1)
    if ancho > 12:
        pygame.draw.rect(lienzo, (150, 96, 116), hoja.inflate(-8, -24), 1)
        pygame.draw.circle(lienzo, (220, 180, 90), (hoja.right - 6, hoja.centery + 6), 2)

    detalles_ramas.luz(lienzo, PUERTA.center, 70, (255, 220, 160), int(60 * abierta))

    return abierta


def dibujar_sonrisa(lienzo: pygame.Surface) -> None:

    """UNA SONRISA ENORME DE OREJA A OREJA ENCIMA DE LA DE SIEMPRE."""

    ojos = personajes.ojos_otra_madre(X_MADRE)
    x = (ojos[0][0] + ojos[1][0]) // 2
    y = ojos[0][1] + 8
    pygame.draw.arc(lienzo, (190, 30, 50), (x - 8, y - 4, 16, 9), 3.3, 6.1, 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    abierta = dibujar_puerta(lienzo, tiempo)

    for i in range(5):
        fase = (tiempo * 0.5 + i / 5) % 1
        x = PUERTA.x + 6 + (i * 11) % PUERTA.width - int(fase * 40)
        y = PUERTA.y + 30 + (i * 37) % 120 + int(math.sin(tiempo * 2 + i) * 4)
        if abierta > 0.3 and fase < 0.8:
            pygame.draw.rect(lienzo, (255, 230, 150), (x, y, 2, 2))

    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)
    dibujar_sonrisa(lienzo)

    mostrar(ventana, lienzo)
