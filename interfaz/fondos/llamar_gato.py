"""FONDO DIBUJADO CON CODIGO: "LOS GATOS NO VIENEN CUANDO LOS LLAMAS".

El pasillo del espejo con la luz rojiza de escarabajo_espejo.py, todavia con
el espejo cerrado. La otra madre sonrie y tiene a Coraline agarrada del
brazo. Coraline grita llamando al gato: su globo en zigzag lleva una carita
de gato. Junto a la ventana del pasillo solo esta la silueta punteada del
gato: no vino. Se usa en cap06_r19.

Lo que se mueve: el grito tiembla y las ondas salen de Coraline, la silueta
del gato aparece y se borra, y los botones de la otra madre brillan.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import espejo_otra_madre
from interfaz.fondos import escarabajo_espejo
from interfaz.fondos import sala_actrices
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = espejo_otra_madre.Y_PISO
X_MADRE = 470
X_CORALINE = 520
GATO_AUSENTE = (604, Y_PISO + 2)
GRITO = pygame.Rect(530, 120, 52, 38)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    espejo_otra_madre.dibujar_pasillo(lienzo)
    espejo_otra_madre.dibujar_marco(lienzo)
    espejo_otra_madre.dibujar_vidrio(lienzo)
    escarabajo_espejo.oscurecer(lienzo)

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "normal")
    pegar_con_contorno(lienzo, capa)

    sala_actrices.dibujar_coraline(lienzo, X_CORALINE, True)

    # LA MANO LARGA DE LA OTRA MADRE EN EL BRAZO DE CORALINE
    pygame.draw.line(lienzo, detalles_ramas.COLOR_CONTORNO, (X_MADRE + 10, 196), (X_CORALINE - 8, Y_PISO - 44), 5)
    pygame.draw.line(lienzo, personajes.OTRA_VESTIDO, (X_MADRE + 10, 196), (X_CORALINE - 8, Y_PISO - 44), 3)
    for i in range(3):
        pygame.draw.line(lienzo, personajes.OTRA_PIEL, (X_CORALINE - 10, Y_PISO - 46 + i * 3), (X_CORALINE + 6, Y_PISO - 48 + i * 3))

    brillo(lienzo, (X_MADRE, 170), 80, (200, 60, 60), 40)
    orillas_oscuras(lienzo)

    CAPAS["gato"] = detalles_ramas.silueta_punteada(personajes.sprite_gato(False), (230, 210, 220))

    return lienzo


def dibujar_grito(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN GLOBO DE GRITO EN ZIGZAG CON UNA CARITA DE GATO ADENTRO."""

    temblor = int(math.sin(tiempo * 25) * 1)
    rect = GRITO.move(temblor, 0)

    puntos = []
    for i in range(16):
        angulo = i / 16 * math.pi * 2
        radio = 1.0 if i % 2 == 0 else 0.72
        puntos.append((rect.centerx + int(math.cos(angulo) * rect.width / 2 * radio),
                       rect.centery + int(math.sin(angulo) * rect.height / 2 * radio)))

    pygame.draw.polygon(lienzo, detalles_ramas.COLOR_CONTORNO, [(x + 1, y + 1) for x, y in puntos])
    pygame.draw.polygon(lienzo, detalles_ramas.COLOR_BURBUJA, puntos)

    cx, cy = rect.center
    pygame.draw.circle(lienzo, (24, 22, 28), (cx, cy + 2), 8)
    pygame.draw.polygon(lienzo, (24, 22, 28), [(cx - 8, cy), (cx - 6, cy - 10), (cx - 2, cy - 4)])
    pygame.draw.polygon(lienzo, (24, 22, 28), [(cx + 8, cy), (cx + 6, cy - 10), (cx + 2, cy - 4)])
    for dx in (-3, 3):
        pygame.draw.rect(lienzo, (110, 180, 240), (cx + dx - 1, cy + 1, 3, 2))

    detalles_ramas.ondas(lienzo, (X_CORALINE + 14, Y_PISO - 70), tiempo, (250, 220, 220), True, 3, 0.7)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)
    dibujar_grito(lienzo, tiempo)

    fuerza = (math.sin(tiempo * 1.2) + 1) / 2
    if fuerza > 0.2:
        gato = CAPAS["gato"].copy()
        gato.set_alpha(int(220 * fuerza))
        lienzo.blit(gato, (GATO_AUSENTE[0] - gato.get_width() // 2, GATO_AUSENTE[1] - gato.get_height()))

    mostrar(ventana, lienzo)
