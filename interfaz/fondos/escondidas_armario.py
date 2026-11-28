"""FONDO DIBUJADO CON CODIGO: EN CUANTO CIERRA EL ARMARIO, LA PUERTA SE ABRE.

Adentro de un armario oscuro, entre abrigos colgados. La puerta del armario
se abre y entra la luz: ahi esta la otra madre, sonriendo, que la mira desde
arriba con sus botones. "¿JUGAMOS A LAS ESCONDIDAS? DESPUES DE COMER". A
Coraline le da un escalofrio. Se usa en
cap03_r21 (escena volteada: las letras van al reves).

Lo que se mueve: la luz de la puerta que se abre (ciclo de 7 s), los abrigos
que se mecen, los botones y el escalofrio.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import partes_ramas

Y_PISO = 300
X_CORALINE = 470
X_MADRE = 584
PUERTA = pygame.Rect(530, 40, 110, Y_PISO - 40)
ABRIGOS = [(414, (90, 60, 70)), (438, (60, 80, 100)), (500, (110, 90, 60))]

CAPAS = {}


def crear_capas() -> None:

    adentro = pygame.Surface((ANCHO, ALTO))
    adentro.fill((24, 18, 22))
    for x in range(0, ANCHO, 16):
        pygame.draw.line(adentro, (30, 24, 28), (x, 0), (x, ALTO))
    pygame.draw.line(adentro, (90, 80, 70), (400, 60), (530, 60), 2)
    CAPAS["adentro"] = adentro

    luz = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.rect(luz, (250, 220, 170), PUERTA)
    pygame.draw.polygon(luz, (250, 220, 170, 70), [(PUERTA.x, PUERTA.y), (PUERTA.x, Y_PISO), (PUERTA.x - 80, ALTO), (PUERTA.x - 10, ALTO)])
    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "normal")
    pegar_con_contorno(luz, capa)
    CAPAS["puerta"] = luz


def dibujar_abrigos(lienzo: pygame.Surface, tiempo: float) -> None:

    capa = capa_vacia()
    for i, (x, color) in enumerate(ABRIGOS):
        mece = int(math.sin(tiempo * 1.2 + i) * 2)
        pygame.draw.line(capa, (120, 110, 100), (x, 60), (x + mece, 70))
        pygame.draw.polygon(capa, color, [(x - 12 + mece, 72), (x + 12 + mece, 72), (x + 16 + mece, 190), (x - 16 + mece, 190)])
    pegar_con_contorno(lienzo, capa)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "adentro" not in CAPAS:
        crear_capas()

    tiempo = pygame.time.get_ticks() / 1000
    abierta = min(1.0, (tiempo % 7) / 1.2)

    lienzo = CAPAS["adentro"].copy()
    dibujar_abrigos(lienzo, tiempo)

    puerta = CAPAS["puerta"].copy()
    puerta.set_alpha(int(255 * abierta))
    lienzo.blit(puerta, (0, 0))

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    if abierta >= 1:
        personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)

        for i in range(3):
            y = Y_PISO - 60 + i * 9
            pygame.draw.line(lienzo, (190, 210, 240), (X_CORALINE - 24, y), (X_CORALINE - 28, y + 2))

        if tiempo % 7 > 2:
            partes_ramas.globo_con_letras(lienzo, (X_MADRE - 40, 100), "¿JUGAMOS A LAS ESCONDIDAS?", (X_MADRE, 158))

    mostrar(ventana, lienzo)
