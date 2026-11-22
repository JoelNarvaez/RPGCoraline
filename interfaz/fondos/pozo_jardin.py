"""FONDO DIBUJADO CON CODIGO: EL POZO VISTO DESDE ARRIBA, EN EL PASTO.

Es el fondo del minijuego cap13_m01: Coraline llega al pozo con el mantel
bajo el brazo y tiene que taparle la boca sin que se note el agujero. Se ve
desde arriba, como si ella estuviera parada a la orilla: el pasto del claro,
matas altas, florecitas y, en medio a la derecha, el aro de piedras con musgo
y la boca negra del pozo (justo donde el minijuego espera el mantel). Abajo
a la izquierda se ve la sombra de Coraline. El mantel lo dibuja el minijuego.

Lo que se mueve: las matas de pasto que se mecen, una mariposa y el aire
frio que sale del pozo.
"""

import math
import random

import pygame

import config
from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, orillas_oscuras, mostrar
from interfaz.fondos import jardin_pozo

# EL MINIJUEGO PONE LA ZONA DEL POZO EN (ANCHO - 300, ALTO / 2) DE LA VENTANA (EL LIENZO ES LA MITAD)
POZO = ((config.ANCHO - 300) // 2, config.ALTO // 4)
RADIO = 36

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    lienzo.fill((104, 146, 70))
    azar = random.Random(21)

    # PASTO DESDE ARRIBA: MANCHAS Y RAYITAS EN TODAS DIRECCIONES
    for _ in range(40):
        x, y = azar.randrange(ANCHO), azar.randrange(ALTO)
        r = azar.randint(10, 30)
        pygame.draw.ellipse(lienzo, mezclar((104, 146, 70), (60, 100, 50), azar.random() * 0.6), (x - r, y - r // 2, r * 2, r))
    for _ in range(900):
        x, y = azar.randrange(ANCHO), azar.randrange(ALTO)
        color = (130, 170, 84) if azar.random() < 0.5 else (74, 112, 52)
        pygame.draw.line(lienzo, color, (x, y), (x + azar.randint(-2, 2), y + azar.randint(-2, 2)))
    for _ in range(50):
        x, y = azar.randrange(ANCHO), azar.randrange(ALTO)
        color = [(250, 250, 240), (250, 210, 90), (230, 130, 160)][azar.randrange(3)]
        lienzo.set_at((x, y), color)
        lienzo.set_at((x + 1, y), color)

    # EL ARO DE PIEDRAS, CON MUSGO, Y LA BOCA NEGRA
    x, y = POZO
    pygame.draw.circle(lienzo, (60, 80, 50), (x + 4, y + 6), RADIO + 8)
    for k in range(16):
        angulo = k * math.pi / 8
        px = x + int(math.cos(angulo) * (RADIO + 2))
        py = y + int(math.sin(angulo) * (RADIO + 2))
        pygame.draw.circle(lienzo, COLOR_CONTORNO, (px, py), 8)
        pygame.draw.circle(lienzo, jardin_pozo.COLOR_PIEDRA if k % 2 else jardin_pozo.COLOR_PIEDRA_OSCURA, (px, py), 7)
        if k % 3 == 0:
            pygame.draw.circle(lienzo, (90, 130, 70), (px - 2, py - 2), 3)
    pygame.draw.circle(lienzo, (14, 14, 20), POZO, RADIO - 4)
    pygame.draw.circle(lienzo, (4, 4, 8), POZO, RADIO - 12)

    # LA SOMBRA DE CORALINE, ABAJO A LA IZQUIERDA
    sombra = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.ellipse(sombra, (0, 0, 0, 70), (90, 300, 50, 70))
    pygame.draw.circle(sombra, (0, 0, 0, 70), (115, 296), 14)
    lienzo.blit(sombra, (0, 0))

    orillas_oscuras(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    # MATAS DE PASTO ALTO QUE SE MECEN (VISTAS DESDE ARRIBA PARECEN ESTRELLITAS)
    for k, (mx, my) in enumerate([(380, 120), (600, 260), (420, 300), (560, 80), (300, 220), (620, 160)]):
        for h in range(6):
            angulo = h * 1.05 + math.sin(tiempo * 1.5 + k) * 0.2
            pygame.draw.line(lienzo, (70, 110, 50), (mx, my), (mx + int(math.cos(angulo) * 9), my + int(math.sin(angulo) * 9)), 2)

    # AIRE FRIO QUE SALE DE LA BOCA DEL POZO
    for k in range(4):
        fase = (tiempo * 0.5 + k / 4) % 1
        angulo = k * 1.6 + tiempo * 0.3
        r = int(8 + fase * 26)
        px = POZO[0] + int(math.cos(angulo) * r)
        py = POZO[1] + int(math.sin(angulo) * r)
        lienzo.set_at((px, py), mezclar((200, 220, 240), (20, 20, 30), fase))

    # UNA MARIPOSA
    x = 330 + int(math.sin(tiempo * 0.6) * 120)
    y = 140 + int(math.cos(tiempo * 0.9) * 60)
    ala = 1 + int(abs(math.sin(tiempo * 12)) * 3)
    pygame.draw.ellipse(lienzo, (250, 200, 90), (x - ala - 1, y - 2, ala + 1, 4))
    pygame.draw.ellipse(lienzo, (250, 200, 90), (x + 1, y - 2, ala + 1, 4))

    mostrar(ventana, lienzo)
