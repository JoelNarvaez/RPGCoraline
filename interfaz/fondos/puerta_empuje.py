"""FONDO DIBUJADO CON CODIGO: DEL LADO DE CASA, EMPUJANDO LA PUERTA.

Es el fondo del minijuego cap11_m02. Coraline ya cruzo el pasillo y esta en
su salon de verdad (el verde azulado de salon_puerta.py, cap. 1), pero la
puerta pequena todavia no cierra: del otro lado empuja la otra madre. La
puerta, la mano y la barra las dibuja el minijuego en el centro, asi que aqui
solo esta el salon de noche, con una luz fria que sale del hueco de la
puerta y la sombra de Coraline estirada en el piso.

Lo que se mueve: la luz fria que late desde el centro y el polvo que tiembla
con cada empujon.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import brillo, orillas_oscuras, mostrar
from interfaz.fondos import salon_puerta

CENTRO = (320, 190)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    salon_puerta.dibujar_pared(lienzo)
    salon_puerta.dibujar_piso(lienzo)
    salon_puerta.dibujar_cocina(lienzo, False)

    # DE NOCHE: TODO MAS OSCURO Y AZUL
    lienzo.fill((120, 140, 170), special_flags=pygame.BLEND_MULT)

    # LA SOMBRA DE CORALINE, ESTIRADA EN EL PISO, EMPUJANDO
    sombra = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(sombra, (0, 0, 0, 90), [(250, 300), (290, 300), (150, 360), (90, 360)])
    lienzo.blit(sombra, (0, 0))

    orillas_oscuras(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    late = (math.sin(tiempo * 3) + 1) / 2
    brillo(lienzo, CENTRO, 150, (140, 190, 230), 40 + int(late * 30))

    for k in range(16):
        x = 200 + (k * 29) % 240 + int(math.sin(tiempo * 11 + k) * 2)
        y = 80 + (k * 47) % 220 + int(math.cos(tiempo * 9 + k) * 2)
        lienzo.set_at((x, y), (200, 220, 230))

    mostrar(ventana, lienzo)
