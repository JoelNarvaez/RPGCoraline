"""FONDO DIBUJADO CON CODIGO: UNAS ROJAS EN LA RENDIJA.

Acercamiento a la puerta pequena del salon de verdad, de noche
(manos_fantasma.py). Coraline la abrio un poco para ver y por la rendija
algo palido intenta colarse: unos dedos larguisimos con unas rojas que
tantean la orilla de la puerta. Las manos heladas de los ninos fantasma
vuelven a apoyarse en la puerta, brillando azul, y empujan junto con ella.
Se usa en cap11_r05.

Lo que se mueve: los dedos que tantean y se estiran, el brillo de las manos
fantasma, los fantasmas que flotan, la rendija que se abre y se cierra un
poquito y Coraline que empuja con esfuerzo.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import manos_fantasma
from interfaz.fondos import hueco_espejo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

PUERTA = manos_fantasma.PUERTA
Y_PISO = manos_fantasma.Y_PISO
X_CORALINE = manos_fantasma.X_CORALINE

CAMARA_X = 270
CAMARA_Y = 150
CAMARA_ANCHO = 270

CAPAS = {}


def dibujar_dedos(lienzo: pygame.Surface, rendija: int, tiempo: float) -> None:

    """CINCO DEDOS LARGOS QUE SALEN DE LA RENDIJA Y SE AGARRAN DE LA ORILLA DE LA PUERTA."""

    for k in range(5):
        y = PUERTA.y + 20 + k * 8
        largo = rendija + 4 + int((math.sin(tiempo * 3 + k * 1.3) + 1) * 3)
        x = PUERTA.x
        punta = (x + largo, y + int(math.sin(tiempo * 5 + k) * 2))
        pygame.draw.line(lienzo, personajes.MANO_HUESO, (x, y), punta, 3)
        pygame.draw.line(lienzo, personajes.MANO_HUESO_SOMBRA, (x, y + 2), (punta[0], punta[1] + 2))
        pygame.draw.rect(lienzo, personajes.MANO_UNAS, (punta[0] - 1, punta[1] - 1, 3, 3))
        lienzo.set_at((punta[0], punta[1] - 1), personajes.MANO_UNAS_BRILLO)


def dibujar_fantasmas(lienzo: pygame.Surface, tiempo: float) -> None:

    """LOS TRES NINOS ENCIMA DE CORALINE Y SUS MANOS HELADAS EN LA PUERTA, BRILLANDO."""

    fuerza = 0.75 + math.sin(tiempo * 2) * 0.25
    for quien, dx, dy in [("capa", -28, Y_PISO - 104), ("cofia", -10, Y_PISO - 100), ("pequeno", 8, Y_PISO - 92)]:
        hueco_espejo.dibujar_fantasma(lienzo, quien, X_CORALINE + dx, dy, tiempo, int(fuerza * 160))

    for y in [PUERTA.y + 14, PUERTA.y + 40, PUERTA.y + 62]:
        mano = (PUERTA.x + 30, y)
        detalles_ramas.luz(lienzo, mano, 14, (200, 230, 255), int(fuerza * 130))
        pygame.draw.circle(lienzo, hueco_espejo.COLOR_FANTASMA, mano, 4)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fondo" not in CAPAS:
        CAPAS["fondo"] = manos_fantasma.crear_fondo()

    tiempo = pygame.time.get_ticks() / 1000

    salon = CAPAS["fondo"].copy()

    # LA RENDIJA NO SE CIERRA NI SE ABRE: LAS DOS FUERZAS SE EMPUJAN
    rendija = 8 + int(math.sin(tiempo * 7) * 2)
    manos_fantasma.dibujar_puerta(salon, rendija)
    dibujar_dedos(salon, rendija, tiempo)
    manos_fantasma.dibujar_coraline(salon, tiempo)
    dibujar_fantasmas(salon, tiempo)

    lienzo = detalles_ramas.camara(salon, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)
    partes_ramas.orillas(lienzo)

    mostrar(ventana, lienzo)
