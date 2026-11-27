"""FONDO DIBUJADO CON CODIGO: CORALINE METE LA MANO EN LO BORROSO.

Acercamiento a la orilla del jardin (la escena de orilla_jardin.py, con
Coraline ya pegada a la niebla). Su brazo entra en lo borroso y la mano se
deshace en la niebla: no siente nada. El gato, sentado ya dentro de lo
borroso, la mira con algo parecido a la lastima. Se usa en cap04_r09.

Lo que se mueve: la mano entra y sale de la niebla, unas motitas se despegan
de los dedos y el gato suspira con un globito.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, mostrar
from interfaz.fondos import orilla_jardin
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

X_CORALINE = 520
X_GATO = 594                       # sentado ya dentro de la niebla, mirandola
INICIO_BORROSO = 548

# EL ACERCAMIENTO: 320 x 180 PIXELES DE LA ESCENA, AGRANDADOS AL DOBLE
CAMARA = (290, 150, 320)

MANGA = (232, 190, 52)
MANGA_SOMBRA = (186, 140, 30)
PIEL = (236, 196, 168)

CAPAS = {}


def a_pantalla(x: float, y: float) -> tuple:

    """CONVIERTE UN PUNTO DE LA ESCENA ORIGINAL A LA PANTALLA ACERCADA."""

    escala = ANCHO / CAMARA[2]
    return (int((x - CAMARA[0]) * escala), int((y - CAMARA[1]) * escala))


def crear_fijo() -> pygame.Surface:

    """LA ORILLA DEL JARDIN CON CORALINE PEGADA A LA NIEBLA, YA ACERCADA."""

    escena = orilla_jardin.crear_escena(X_CORALINE, INICIO_BORROSO)
    personajes.dibujar_gato(escena, X_GATO, orilla_jardin.Y_PISO + 2, False, 0)

    return detalles_ramas.camara(escena, *CAMARA)


def dibujar_brazo(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL BRAZO SALE DEL HOMBRO Y SE METE A LA NIEBLA. LA MANO SE VE CADA VEZ MAS TRANSPARENTE."""

    hombro = a_pantalla(X_CORALINE + 8, orilla_jardin.Y_PISO - 52)
    adentro = (math.sin(tiempo * 0.9) + 1) / 2          # 0 = afuera, 1 = metida
    largo = 40 + int(adentro * 22)
    punta = (hombro[0] + largo, hombro[1] - 10)

    pygame.draw.line(lienzo, detalles_ramas.COLOR_CONTORNO, hombro, punta, 12)
    pygame.draw.line(lienzo, MANGA, hombro, punta, 9)
    pygame.draw.line(lienzo, MANGA_SOMBRA, (hombro[0], hombro[1] + 3), (punta[0], punta[1] + 3), 3)

    # LA MANO, MEDIO BORRADA POR LA NIEBLA
    mano = pygame.Surface((22, 16), pygame.SRCALPHA)
    pygame.draw.ellipse(mano, (*PIEL, 255), (0, 2, 16, 12))
    for i in range(4):
        pygame.draw.rect(mano, (*PIEL, 255), (12, 2 + i * 3, 8, 2))
    mano.set_alpha(int(255 - adentro * 200))
    lienzo.blit(mano, (punta[0] - 2, punta[1] - 8))

    # MOTITAS DE NADA QUE SE DESPEGAN DE LOS DEDOS
    for i in range(8):
        fase = (tiempo * 0.7 + i / 8) % 1
        x = punta[0] + 14 + int(fase * 50) + (i * 7) % 12
        y = punta[1] - 6 + int(math.sin(tiempo * 2 + i) * 8) - int(fase * 14)
        color = (210, 204, 226) if fase < 0.6 else (180, 172, 200)
        pygame.draw.rect(lienzo, color, (x, y, 2, 2))


def dibujar_lastima(lienzo: pygame.Surface, tiempo: float) -> None:

    """ENCIMA DEL GATO, UN GLOBITO CON TRES PUNTOS QUE CAEN (LASTIMA, SIN DECIR NADA)."""

    if tiempo % 6 > 4:
        return

    x, y = a_pantalla(X_GATO - 8, orilla_jardin.Y_PISO - 104)
    rect = pygame.Rect(x, y, 34, 18)
    detalles_ramas.burbuja(lienzo, rect, (x + 8, y + 30))

    for i in range(3):
        pygame.draw.rect(lienzo, detalles_ramas.COLOR_TINTA, (x + 8 + i * 7, y + 8 + i, 3, 3))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_brazo(lienzo, tiempo)

    detalles_ramas.luz(lienzo, a_pantalla(X_CORALINE + 40, 240), 60, (220, 210, 240), 18)
    dibujar_lastima(lienzo, tiempo)

    mostrar(ventana, lienzo)
