"""FONDO DIBUJADO CON CODIGO: ESA CARA. LA OTRA MADRE COMO ES DE VERDAD.

El pasillo frio (aranazo_huida.py) visto desde donde esta Coraline, que se
volteo a mirar: la puerta al salon de la otra madre queda grande, a la
derecha, y adentro ya no esta la mama de mentira sino algo altisimo y flaco
como insecto, encorvado para caber en la puerta, con brazos y piernas como
patas y el pelo negro moviendose solo. Sus botones la buscan, de un lado a
otro. En primer plano, de espaldas y de lado, Coraline la mira con la boca
abierta (rayitas de susto). Se usa en cap11_r13.

Lo que se mueve: el pelo que ondea solo, los botones que buscan, la luz de
la puerta que parpadea, la escarcha y el susto de Coraline.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, mezclar, brillo, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_otro
from interfaz.fondos import aranazo_huida
from interfaz.fondos import salon_otro_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = 316
PUERTA = pygame.Rect(470, 30, 150, Y_PISO - 30)
X_MADRE = PUERTA.centerx
X_CORALINE = 440

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    aranazo_huida.dibujar_pasillo(lienzo)

    # LA PUERTA, AHORA MUY GRANDE: TAPIZ COLOR VINO ADENTRO Y LUZ ROJIZA
    pygame.draw.rect(lienzo, (30, 20, 22), PUERTA.inflate(16, 10).move(0, -5))
    pared = pygame.Surface((ANCHO, ALTO))
    salon_otro.dibujar_pared(pared)
    lienzo.blit(pared, PUERTA.topleft, pygame.Rect(200, 0, PUERTA.width, PUERTA.height))
    oscuro = pygame.Surface(PUERTA.size, pygame.SRCALPHA)
    oscuro.fill((60, 0, 20, 90))
    lienzo.blit(oscuro, PUERTA.topleft)
    pygame.draw.rect(lienzo, (70, 40, 36), (PUERTA.x, Y_PISO - 3, PUERTA.width, 5))
    brillo(lienzo, PUERTA.center, 140, (255, 150, 110), 50)

    # EL PISO DEL PASILLO MAS CERCA
    pygame.draw.rect(lienzo, (34, 40, 56), (0, Y_PISO, ANCHO, ALTO - Y_PISO))
    for y in range(Y_PISO + 4, ALTO, 7):
        pygame.draw.line(lienzo, (22, 26, 38), (0, y), (ANCHO, y))

    return lienzo


def dibujar_coraline(lienzo: pygame.Surface, tiempo: float) -> None:

    """CORALINE VOLTEADA HACIA LA PUERTA, CON LA BOCA ABIERTA Y TEMBLANDO."""

    tiembla = int(math.sin(tiempo * 25) * 1)
    sprite = personajes.sprite_coraline_chica(True)
    detalles_ramas.dibujar_sprite(lienzo, sprite, X_CORALINE + tiembla, Y_PISO + 30)

    # LA BOCA ABIERTA DEL SUSTO
    boca = (X_CORALINE + tiembla + 13, Y_PISO + 30 - 58)
    pygame.draw.ellipse(lienzo, (120, 40, 50), (boca[0] - 2, boca[1] - 2, 4, 5))

    detalles_ramas.marca_sorpresa(lienzo, X_CORALINE + 2, Y_PISO + 30 - 92)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    # LA LUZ DE LA PUERTA PARPADEA
    if math.sin(tiempo * 7) > 0.7:
        detalles_ramas.oscurecer(lienzo, (10, 0, 6, 40))

    # ALTISIMA: NO CABE PARADA EN LA PUERTA. LOS BOTONES BUSCAN DE UN LADO A OTRO
    busca = int(math.sin(tiempo * 1.3) * 6)
    salon_otro_ramas.otra_madre_insecto(lienzo, X_MADRE + busca // 3, Y_PISO, 262, tiempo)

    dibujar_coraline(lienzo, tiempo)

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
