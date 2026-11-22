"""FONDO DIBUJADO CON CODIGO: LA VOZ QUE SUSURRA EN EL ATICO.

Coraline acaba de subir por la trampilla al atico del otro mundo (atico_otro.py).
Huele a especias podridas: una neblina verdosa flota a ras del piso. Desde el
fondo, donde todo esta negro, una voz la llama: sus susurros vienen flotando
como rizos palidos y traen burbujas con "mundos nuevos" (un carrusel, un
planeta con anillo, una casita de dulce, una estrella) que le promete si se
queda con la otra madre. En la oscuridad se prenden y se apagan ojos rojos.
Se usa en cap10_n01 y en su rama cap10_r01.

Lo que se mueve: la neblina, los susurros que se acercan y se deshacen, las
burbujas que flotan y brillan, los ojos rojos y la luz de la trampilla.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import atico_otro

Y_PISO = atico_otro.Y_PISO
X_CORALINE = 470
OREJA = (X_CORALINE + 6, Y_PISO - 74)
BOCA_VOZ = (630, 190)                         # de donde sale la voz, en lo mas oscuro

OJOS = [(560, 150), (590, 214), (612, 120), (548, 262), (600, 280), (626, 172), (575, 96)]

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = atico_otro.crear_cuarto().copy()
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_susurros(lienzo: pygame.Surface, tiempo: float) -> None:

    """RIZOS PALIDOS (COMO LETRAS "S") QUE SALEN DE LA OSCURIDAD Y LLEGAN A LA OREJA DE CORALINE."""

    for i in range(7):
        fase = (tiempo * 0.22 + i / 7) % 1
        x = int(BOCA_VOZ[0] + (OREJA[0] + 14 - BOCA_VOZ[0]) * fase)
        y = int(BOCA_VOZ[1] + (OREJA[1] - BOCA_VOZ[1]) * fase + math.sin(fase * 9 + i) * 10)
        alfa = int(min(fase, 1 - fase) * 2 * 255)
        color = mezclar((40, 34, 52), (226, 214, 236), alfa / 255)

        # UNA "S" DE PIXELES QUE SE VA HACIENDO CHIQUITA AL LLEGAR
        tam = 5 if fase < 0.6 else 3
        pygame.draw.arc(lienzo, color, (x - tam, y - tam * 2, tam * 2, tam * 2), 0.2, 3.6, 2)
        pygame.draw.arc(lienzo, color, (x - tam, y, tam * 2, tam * 2), 3.3, 6.6, 2)


def dibujar_mundito(lienzo: pygame.Surface, cual: int, x: int, y: int, tiempo: float) -> None:

    """EL DIBUJITO DENTRO DE CADA BURBUJA: UN MUNDO NUEVO PARA CADA DIA."""

    if cual == 0:
        # CARRUSEL: TECHITO DE RAYAS Y CABALLITOS QUE SUBEN Y BAJAN
        pygame.draw.polygon(lienzo, (226, 80, 110), [(x - 7, y - 2), (x + 7, y - 2), (x, y - 8)])
        pygame.draw.line(lienzo, (250, 230, 200), (x - 3, y - 4), (x + 3, y - 4))
        pygame.draw.line(lienzo, (200, 170, 90), (x - 6, y - 2), (x - 6, y + 6))
        pygame.draw.line(lienzo, (200, 170, 90), (x + 6, y - 2), (x + 6, y + 6))
        sube = int(math.sin(tiempo * 4) * 1.5)
        pygame.draw.rect(lienzo, (250, 240, 230), (x - 3, y + 1 + sube, 3, 2))
        pygame.draw.rect(lienzo, (250, 240, 230), (x + 1, y + 2 - sube, 3, 2))
        pygame.draw.line(lienzo, (120, 70, 60), (x - 7, y + 6), (x + 7, y + 6))
    elif cual == 1:
        # PLANETA CON ANILLO
        pygame.draw.circle(lienzo, (120, 150, 230), (x, y), 5)
        pygame.draw.circle(lienzo, (170, 200, 250), (x - 2, y - 2), 2)
        pygame.draw.ellipse(lienzo, (240, 200, 120), (x - 9, y - 1, 18, 4), 1)
    elif cual == 2:
        # CASITA DE DULCE CON TECHO ROSA
        pygame.draw.rect(lienzo, (226, 170, 110), (x - 5, y - 1, 10, 7))
        pygame.draw.polygon(lienzo, (240, 130, 170), [(x - 7, y - 1), (x + 7, y - 1), (x, y - 7)])
        pygame.draw.rect(lienzo, (120, 70, 50), (x - 1, y + 2, 3, 4))
        lienzo.set_at((x - 3, y + 1), (250, 250, 200))
    else:
        # ESTRELLA QUE GIRA
        for k in range(5):
            angulo = tiempo * 2 + k * 1.2566
            pygame.draw.line(lienzo, (255, 230, 120), (x, y),
                             (x + int(math.cos(angulo) * 6), y + int(math.sin(angulo) * 6)))
        pygame.draw.circle(lienzo, (255, 250, 210), (x, y), 2)


def dibujar_burbujas(lienzo: pygame.Surface, tiempo: float) -> None:

    """BURBUJAS QUE FLOTAN CERCA DE CORALINE, CADA UNA CON UN MUNDO ADENTRO. BRILLAN Y TIEMBLAN."""

    centros = [(520, 150), (552, 110), (512, 96), (568, 176)]

    for i, (bx, by) in enumerate(centros):
        x = bx + int(math.sin(tiempo * 0.9 + i * 1.7) * 6)
        y = by + int(math.cos(tiempo * 1.1 + i * 2.3) * 5)
        radio = 13

        capa = pygame.Surface((radio * 2 + 2, radio * 2 + 2), pygame.SRCALPHA)
        pygame.draw.circle(capa, (190, 170, 230, 50), (radio + 1, radio + 1), radio)
        pygame.draw.circle(capa, (230, 220, 250, 150), (radio + 1, radio + 1), radio, 1)
        lienzo.blit(capa, (x - radio - 1, y - radio - 1))

        dibujar_mundito(lienzo, i, x, y + 1, tiempo + i)

        # REFLEJO DE LA BURBUJA
        lienzo.set_at((x - 6, y - 7), (250, 250, 255))
        lienzo.set_at((x - 7, y - 6), (250, 250, 255))
        lienzo.set_at((x - 5, y - 8), (230, 230, 250))


def dibujar_hilos(lienzo: pygame.Surface, tiempo: float) -> None:

    """HILITOS FINOS QUE SALEN DE LA OSCURIDAD Y AMARRAN LAS BURBUJAS: LA OFERTA TIENE TRUCO."""

    centros = [(520, 150), (552, 110), (512, 96), (568, 176)]

    for i, (bx, by) in enumerate(centros):
        x = bx + int(math.sin(tiempo * 0.9 + i * 1.7) * 6)
        y = by + int(math.cos(tiempo * 1.1 + i * 2.3) * 5)
        medio = ((x + BOCA_VOZ[0]) // 2, (y + BOCA_VOZ[1]) // 2 + 12)
        pygame.draw.lines(lienzo, (70, 56, 80), False, [(x + 13, y), medio, BOCA_VOZ])


def dibujar_boca(lienzo: pygame.Surface, tiempo: float) -> None:

    """EN LO MAS OSCURO, UNA SONRISA PALIDA QUE SE ABRE Y SE CIERRA AL SUSURRAR."""

    abre = (math.sin(tiempo * 5) + 1) / 2
    rect = pygame.Rect(BOCA_VOZ[0] - 12, BOCA_VOZ[1] - 3, 22, 4 + int(abre * 4))
    pygame.draw.arc(lienzo, (150, 120, 130), rect, math.pi + 0.3, 2 * math.pi - 0.3, 1)
    if abre > 0.5:
        pygame.draw.line(lienzo, (90, 70, 80), (rect.x + 5, rect.y + 2), (rect.right - 5, rect.y + 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    atico_otro.dibujar_luz_trampilla(lienzo, tiempo)
    atico_otro.dibujar_ojos_rojos(lienzo, tiempo, OJOS)
    dibujar_hilos(lienzo, tiempo)
    dibujar_burbujas(lienzo, tiempo)
    dibujar_susurros(lienzo, tiempo)
    dibujar_boca(lienzo, tiempo)
    atico_otro.dibujar_neblina(lienzo, tiempo)

    mostrar(ventana, lienzo)
