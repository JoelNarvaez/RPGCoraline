"""FONDO DIBUJADO CON CODIGO: EL SUENO DEL PICNIC EN EL PRADO.

Coraline suena con un prado de verano: cielo de pastel, lomas verdes, un
arbol grande y muchas flores. En un mantel de cuadros hay un picnic (tetera,
tacitas y sandwiches) y con ella estan los tres ninos fantasma, por fin
libres: son los mismos de hueco_espejo.py (cap. 7), pero ahora con color y
sonriendo. Al despedirse, la nina de la cofia le advierte que todavia no
termina: en su burbuja aparece la mano blanca de unas rojas con un "!".
Se usa en cap12_n03 y en su rama cap12_r03.

Lo que se mueve: los ninos que flotan, las mariposas, los petalos que vuelan,
los rayos del sol que giran despacio y la burbuja de advertencia que late.
"""

import math
import random

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, degradado, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import hueco_espejo

Y_PISO = 296
SOL = (560, 52)
X_CORALINE = 418
MANTEL = [(444, 284), (606, 284), (628, 318), (424, 318)]
BURBUJA = pygame.Rect(566, 136, 40, 30)

# (quien, x, y de la cabeza, color de su ropa)
NINOS = [("capa", 470, Y_PISO - 94, (110, 130, 210)), ("cofia", 586, Y_PISO - 92, (230, 150, 170)),
         ("pequeno", 530, Y_PISO - 104, (240, 210, 110))]

CAPAS = {}


# --------------------------------------------------
# LOS NINOS, YA LIBRES: CON COLOR Y SONRIENDO
# --------------------------------------------------

def sprite_nino(quien: str, color: tuple) -> pygame.Surface:

    """EL FANTASMA DEL CAP. 7 PINTADO DE COLOR, CON CARA DE NINO CONTENTO."""

    clave = "nino_" + quien
    if clave in CAPAS:
        return CAPAS[clave]

    sprite = hueco_espejo.sprite_fantasma(quien).copy()
    sprite.fill(color + (255,), special_flags=pygame.BLEND_RGBA_MULT)

    piel = (240, 200, 170)
    if quien == "pequeno":
        cara = (20, 40)
        pygame.draw.circle(sprite, piel, cara, 6)
    else:
        cara = (20, 15)
        pygame.draw.ellipse(sprite, piel, (14, 8, 12, 15))
        pelo = (250, 246, 236) if quien == "capa" else (250, 236, 240)
        pygame.draw.arc(sprite, pelo, (13, 6, 14, 10), 0.2, 2.9, 2)

    # OJITOS, SONRISA Y CACHETES
    pygame.draw.rect(sprite, (60, 40, 50), (cara[0] - 4, cara[1] - 2, 2, 2))
    pygame.draw.rect(sprite, (60, 40, 50), (cara[0] + 2, cara[1] - 2, 2, 2))
    pygame.draw.arc(sprite, (150, 60, 70), (cara[0] - 3, cara[1], 6, 4), 3.4, 6.0, 1)
    sprite.set_at((cara[0] - 5, cara[1] + 1), (236, 140, 150))
    sprite.set_at((cara[0] + 4, cara[1] + 1), (236, 140, 150))

    CAPAS[clave] = sprite

    return sprite


# --------------------------------------------------
# PARTE FIJA
# --------------------------------------------------

def dibujar_paisaje(lienzo: pygame.Surface) -> None:

    """CIELO PASTEL, LOMAS, EL ARBOL GRANDE Y FLORES POR TODOS LADOS."""

    degradado(lienzo, pygame.Rect(0, 0, ANCHO, 200), (150, 196, 236), (250, 220, 196), 12)
    brillo(lienzo, SOL, 90, (255, 240, 190), 120)
    pygame.draw.circle(lienzo, (255, 244, 200), SOL, 16)

    # NUBES REDONDITAS
    for cx, cy in [(380, 60), (470, 90), (620, 110)]:
        for dx, r in [(-10, 8), (0, 11), (11, 8)]:
            pygame.draw.circle(lienzo, (255, 252, 246), (cx + dx, cy), r)

    # LOMAS: UNA LEJANA AZULOSA Y UNA CERCANA VERDE
    pygame.draw.ellipse(lienzo, (150, 190, 150), (200, 170, 520, 120))
    pygame.draw.ellipse(lienzo, (120, 176, 110), (-100, 190, 520, 140))
    pygame.draw.rect(lienzo, (110, 170, 96), (0, 236, ANCHO, ALTO - 236))
    degradado(lienzo, pygame.Rect(0, 250, ANCHO, ALTO - 250), (110, 170, 96), (70, 130, 70), 6)

    # EL ARBOL GRANDE A LA DERECHA
    pygame.draw.rect(lienzo, (110, 76, 56), (618, 150, 14, Y_PISO - 150))
    for cx, cy, r in [(626, 120, 34), (600, 140, 24), (640, 150, 26), (612, 104, 22)]:
        pygame.draw.circle(lienzo, (80, 150, 80), (cx, cy), r)
        pygame.draw.circle(lienzo, (110, 180, 100), (cx - 6, cy - 6), r // 2)

    # FLORES
    colores = [(250, 250, 240), (250, 200, 80), (236, 120, 150), (170, 140, 230)]
    azar = random.Random(12)
    for k in range(110):
        x = azar.randrange(ANCHO)
        y = 244 + azar.randrange(ALTO - 250)
        color = colores[k % 4]
        lienzo.set_at((x, y), color)
        lienzo.set_at((x + 1, y), color)
        lienzo.set_at((x, y - 1), mezclar(color, (255, 255, 255), 0.4))
        lienzo.set_at((x, y + 2), (70, 130, 60))


def dibujar_picnic(lienzo: pygame.Surface) -> None:

    """EL MANTEL DE CUADROS ROJOS CON LA TETERA, LAS TACITAS Y LOS SANDWICHES."""

    pygame.draw.polygon(lienzo, (246, 240, 230), MANTEL)
    for k in range(9):
        t = k / 9
        arriba = (MANTEL[0][0] + (MANTEL[1][0] - MANTEL[0][0]) * t, MANTEL[0][1])
        abajo = (MANTEL[3][0] + (MANTEL[2][0] - MANTEL[3][0]) * t, MANTEL[3][1])
        if k % 2 == 0:
            siguiente = (k + 1) / 9
            pygame.draw.polygon(lienzo, (210, 70, 80), [arriba, (MANTEL[0][0] + (MANTEL[1][0] - MANTEL[0][0]) * siguiente, MANTEL[0][1]),
                                                        (MANTEL[3][0] + (MANTEL[2][0] - MANTEL[3][0]) * siguiente, MANTEL[3][1]), abajo])
    for y in [292, 302, 312]:
        pygame.draw.line(lienzo, (230, 140, 150), (440 - (y - 284) // 2, y), (612 + (y - 284) * 2 // 3, y))
    pygame.draw.polygon(lienzo, COLOR_CONTORNO, MANTEL, 1)

    # TETERA, TACITAS Y SANDWICHES
    pygame.draw.ellipse(lienzo, (246, 246, 250), (512, 280, 22, 16))
    pygame.draw.line(lienzo, (246, 246, 250), (533, 286), (540, 282), 2)
    pygame.draw.rect(lienzo, (120, 160, 220), (519, 277, 8, 3))
    for x in [474, 556, 586]:
        pygame.draw.rect(lienzo, (246, 246, 250), (x, 292, 7, 6))
        pygame.draw.ellipse(lienzo, (200, 160, 120), (x - 3, 297, 13, 4))
    for x in [494, 504]:
        pygame.draw.polygon(lienzo, (240, 220, 170), [(x, 306), (x + 10, 306), (x + 5, 298)])
        pygame.draw.line(lienzo, (130, 180, 100), (x + 1, 304), (x + 9, 304))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    dibujar_paisaje(lienzo)
    dibujar_picnic(lienzo)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 4, True)

    # EL SUENO TIENE LAS ORILLAS SUAVES Y CLARAS, NO OSCURAS
    bruma = pygame.Surface((160, 90), pygame.SRCALPHA)
    for y in range(90):
        for x in range(160):
            d = math.sqrt(((x - 80) / 80) ** 2 * 0.7 + ((y - 45) / 45) ** 2 * 0.5)
            bruma.set_at((x, y), (255, 250, 240, min(160, int(max(0.0, d - 0.5) * 300))))
    lienzo.blit(pygame.transform.smoothscale(bruma, (ANCHO, ALTO)), (0, 0))

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_rayos(lienzo: pygame.Surface, tiempo: float) -> None:

    """RAYOS DEL SOL QUE GIRAN DESPACITO."""

    for k in range(10):
        angulo = k * math.pi / 5 + tiempo * 0.15
        inicio = (SOL[0] + int(math.cos(angulo) * 20), SOL[1] + int(math.sin(angulo) * 20))
        fin = (SOL[0] + int(math.cos(angulo) * 30), SOL[1] + int(math.sin(angulo) * 30))
        pygame.draw.line(lienzo, (255, 236, 170), inicio, fin, 2)


def dibujar_ninos(lienzo: pygame.Surface, tiempo: float) -> None:

    """LOS TRES NINOS FLOTANDO DE CONTENTOS ALREDEDOR DEL MANTEL."""

    for i, (quien, x, y, color) in enumerate(NINOS):
        sprite = sprite_nino(quien, color)
        flota = int(math.sin(tiempo * 1.6 + i * 2) * 3)
        lienzo.blit(sprite, (x - sprite.get_width() // 2, y + flota))


def dibujar_mariposas(lienzo: pygame.Surface, tiempo: float) -> None:

    """MARIPOSAS QUE ALETEAN Y DAN VUELTAS."""

    for k, color in enumerate([(250, 180, 80), (180, 150, 240), (250, 250, 250)]):
        x = 470 + int(math.sin(tiempo * 0.7 + k * 2) * 70)
        y = 180 + int(math.cos(tiempo * 1.1 + k * 3) * 30)
        abre = abs(math.sin(tiempo * 12 + k))
        ala = 1 + int(abre * 3)
        pygame.draw.ellipse(lienzo, color, (x - ala - 1, y - 2, ala + 1, 4))
        pygame.draw.ellipse(lienzo, color, (x + 1, y - 2, ala + 1, 4))
        lienzo.set_at((x, y), (60, 40, 40))
        lienzo.set_at((x, y - 1), (60, 40, 40))


def dibujar_petalos(lienzo: pygame.Surface, tiempo: float) -> None:

    """PETALOS ROSAS QUE VUELAN CON EL AIRE."""

    for k in range(14):
        avance = (tiempo * 0.12 + k / 14) % 1
        x = int(ANCHO - avance * 300) + int(math.sin(tiempo * 2 + k) * 8)
        y = 100 + (k * 23) % 160 + int(avance * 30)
        lienzo.set_at((x, y), (250, 190, 210))
        lienzo.set_at((x + 1, y), (240, 160, 190))


def dibujar_advertencia(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA NINA DE LA COFIA ADVIERTE: EN SU BURBUJA, LA MANO BLANCA Y UN "!" QUE LATE."""

    late = (math.sin(tiempo * 4) + 1) / 2
    burbuja = BURBUJA.inflate(int(late * 2), int(late * 2))

    pygame.draw.ellipse(lienzo, COLOR_CONTORNO, burbuja.inflate(2, 2))
    pygame.draw.ellipse(lienzo, (255, 250, 246), burbuja)
    for k, (dx, dy) in enumerate([(2, 4), (6, 9)]):
        pygame.draw.circle(lienzo, (255, 250, 246), (burbuja.centerx + dx, burbuja.bottom + dy), 3 - k)

    mano = personajes.sprite_mano_otra_madre(int(tiempo * 6) % 3, True)
    lienzo.blit(mano, (burbuja.x + 3, burbuja.centery - mano.get_height() // 2))

    x = burbuja.right - 7
    pygame.draw.rect(lienzo, (220, 50, 60), (x, burbuja.y + 7, 3, 10))
    pygame.draw.rect(lienzo, (220, 50, 60), (x, burbuja.y + 19, 3, 3))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_rayos(lienzo, tiempo)
    dibujar_petalos(lienzo, tiempo)
    dibujar_ninos(lienzo, tiempo)
    dibujar_mariposas(lienzo, tiempo)
    dibujar_advertencia(lienzo, tiempo)

    mostrar(ventana, lienzo)
