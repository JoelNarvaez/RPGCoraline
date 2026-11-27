"""FONDO DIBUJADO CON CODIGO: LA OTRA MADRE ADORA LOS JUEGOS... Y NUNCA PIERDE.

El pasillo lila del espejo (espejo_otra_madre.py). La otra madre, encantada,
le ofrece otro juego: alrededor de ella giran los juegos (el avion, el
rompecabezas y la pelota de espejo_otra_madre.py, mas un dado y una carta) y,
arriba de su cabeza, una coronita dorada: siempre gana. Sus botones brillan
mas que nunca. Coraline la mira con una gotita de nervios. Se usa en
cap06_r15.

Lo que se mueve: los juegos dan vueltas, la corona destella y los botones
brillan.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import espejo_otra_madre
from interfaz.fondos import sala_actrices
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = espejo_otra_madre.Y_PISO
X_MADRE = 540
X_CORALINE = 452
CENTRO = (X_MADRE, 150)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    espejo_otra_madre.dibujar_pasillo(lienzo)
    espejo_otra_madre.dibujar_marco(lienzo)
    espejo_otra_madre.dibujar_vidrio(lienzo)

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "brazos_abiertos")
    pegar_con_contorno(lienzo, capa)

    sala_actrices.dibujar_coraline(lienzo, X_CORALINE, True)

    brillo(lienzo, CENTRO, 90, (255, 210, 230), 40)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_juego(lienzo: pygame.Surface, juego: str, x: int, y: int) -> None:

    """LOS JUEGOS DE espejo_otra_madre.py MAS UN DADO Y UNA CARTA, EN UN CIRCULITO BLANCO."""

    pygame.draw.circle(lienzo, detalles_ramas.COLOR_CONTORNO, (x, y), 13)
    pygame.draw.circle(lienzo, (246, 238, 240), (x, y), 12)

    if juego == "dado":
        pygame.draw.rect(lienzo, (250, 250, 250), (x - 7, y - 7, 14, 14), border_radius=3)
        pygame.draw.rect(lienzo, detalles_ramas.COLOR_TINTA, (x - 7, y - 7, 14, 14), 1, border_radius=3)
        for dx, dy in [(-3, -3), (0, 0), (3, 3)]:
            pygame.draw.rect(lienzo, detalles_ramas.COLOR_TINTA, (x + dx - 1, y + dy - 1, 2, 2))
    elif juego == "carta":
        pygame.draw.rect(lienzo, (250, 246, 236), (x - 6, y - 8, 12, 16), border_radius=2)
        pygame.draw.rect(lienzo, detalles_ramas.COLOR_TINTA, (x - 6, y - 8, 12, 16), 1, border_radius=2)
        detalles_ramas.corazon(lienzo, x - 3, y - 3, (200, 40, 50), 1)
    else:
        espejo_otra_madre.dibujar_juego(lienzo, juego, x, y)


def dibujar_ronda(lienzo: pygame.Surface, tiempo: float) -> None:

    """LOS CINCO JUEGOS DAN VUELTAS ALREDEDOR DE LA OTRA MADRE (UN ANILLO ACHATADO)."""

    juegos = ["avion", "rompecabezas", "pelota", "dado", "carta"]

    for i, juego in enumerate(juegos):
        angulo = tiempo * 0.9 + i / len(juegos) * math.pi * 2
        x = CENTRO[0] + int(math.cos(angulo) * 62)
        y = CENTRO[1] + int(math.sin(angulo) * 26)
        dibujar_juego(lienzo, juego, x, y)


def dibujar_corona(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA CORONITA DORADA FLOTANDO SOBRE SU CABEZA (LA QUE SIEMPRE GANA)."""

    x, y = X_MADRE, 92 + int(math.sin(tiempo * 2) * 2)
    puntas = [(x - 10, y + 8), (x - 10, y - 2), (x - 5, y + 3), (x, y - 5), (x + 5, y + 3), (x + 10, y - 2), (x + 10, y + 8)]
    pygame.draw.polygon(lienzo, detalles_ramas.COLOR_CONTORNO, [(px, py + 1) for px, py in puntas])
    pygame.draw.polygon(lienzo, (240, 200, 70), puntas)
    pygame.draw.circle(lienzo, (200, 40, 60), (x, y + 3), 2)

    if (tiempo * 0.8) % 1 < 0.2:
        pygame.draw.line(lienzo, (255, 255, 220), (x + 12, y - 8), (x + 18, y - 8))
        pygame.draw.line(lienzo, (255, 255, 220), (x + 15, y - 11), (x + 15, y - 5))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo * 3, False, True)
    detalles_ramas.luz(lienzo, personajes.ojos_otra_madre(X_MADRE)[0], 10, (255, 230, 240), 60)
    dibujar_ronda(lienzo, tiempo)
    dibujar_corona(lienzo, tiempo)

    if tiempo % 3 < 2:
        detalles_ramas.gotita(lienzo, X_CORALINE - 12, Y_PISO - 84)

    mostrar(ventana, lienzo)
