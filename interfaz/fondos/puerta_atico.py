"""FONDO DIBUJADO CON CODIGO: LA PUERTA CERRADA DEL ATICO.

El descanso de la escalera, arriba de todo, con los colores del atico de
atico_ratones.py. El anciano ya cerro la puerta y Coraline pega la oreja a
la madera. Por la rendija de abajo sale luz del foco y una musiquita de
flautas diminutas. A un lado, la ventanita de la escalera empieza a mojarse.
Se usa en cap01_r13 y cap01_r14.

Lo que se mueve: las notitas que salen por debajo de la puerta, la luz de la
rendija que tiembla (algo pasa corriendo del otro lado) y las gotas.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mezclar, degradado, brillo, orillas_oscuras, mostrar
from interfaz.fondos.pintura import tablas_de_madera
from interfaz.fondos import atico_ratones
from interfaz.fondos import personajes

Y_PISO = 300
PUERTA = pygame.Rect(540, 150, 56, Y_PISO - 150)
VENTANITA = pygame.Rect(450, 76, 30, 40)
X_CORALINE = 521

CAPAS = {}


def dibujar_descanso(lienzo: pygame.Surface) -> None:

    """PARED CON PAPEL VIEJO, TECHO BAJO, PISO DE TABLAS Y EL BARANDAL QUE BAJA A LA IZQUIERDA."""

    pared = atico_ratones.COLOR_PARED
    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_PISO), (60, 46, 34), mezclar(pared, (0, 0, 0), 0.2), 16)

    for x in range(0, ANCHO, 16):
        pygame.draw.line(lienzo, mezclar(pared, (40, 28, 20), 0.45), (x, 40), (x, Y_PISO))

    pygame.draw.rect(lienzo, atico_ratones.COLOR_MADERA_OSCURA, (0, 0, ANCHO, 30))
    pygame.draw.line(lienzo, atico_ratones.COLOR_MADERA, (0, 30), (ANCHO, 30), 4)

    tablas_de_madera(lienzo, pygame.Rect(0, Y_PISO, ANCHO, ALTO - Y_PISO), atico_ratones.COLOR_MADERA, 9)

    # VENTANITA DE LA ESCALERA CON CIELO DE LLUVIA (LAS GOTAS VAN APARTE)
    pygame.draw.rect(lienzo, atico_ratones.COLOR_MADERA, VENTANITA.inflate(8, 8))
    degradado(lienzo, VENTANITA, (96, 104, 120), (130, 138, 150), 4)
    pygame.draw.line(lienzo, atico_ratones.COLOR_MADERA, VENTANITA.midtop, VENTANITA.midbottom, 2)

    # BARANDAL DE LA ESCALERA QUE BAJA HACIA LA IZQUIERDA
    capa = capa_vacia()
    madera = atico_ratones.COLOR_MADERA

    for k in range(6):
        x = 410 + k * 14
        arriba = 218 + (6 - k) * 6 - 36
        pygame.draw.rect(capa, madera, (x, arriba, 4, Y_PISO - arriba))

    pygame.draw.line(capa, madera, (396, 230), (494, 182), 6)
    pygame.draw.rect(capa, madera, (488, 172, 10, Y_PISO - 172))
    pygame.draw.circle(capa, mezclar(madera, (255, 255, 255), 0.2), (493, 170), 6)

    pegar_con_contorno(lienzo, capa)


def dibujar_puerta(lienzo: pygame.Surface) -> None:

    """PUERTA DE TABLAS CON PERILLA, UN LETRERITO DEL CIRCO Y LA RENDIJA DE ABAJO."""

    capa = capa_vacia()

    pygame.draw.rect(capa, atico_ratones.COLOR_MADERA_OSCURA, PUERTA.inflate(10, 6).move(0, -3))
    tablas_de_madera(capa, PUERTA, (112, 78, 52), 12)

    for y in [PUERTA.y + 20, PUERTA.bottom - 30]:
        pygame.draw.rect(capa, (80, 56, 40), (PUERTA.x + 2, y, PUERTA.width - 4, 6))

    pygame.draw.circle(capa, (210, 180, 90), (PUERTA.x + 8, PUERTA.centery + 6), 3)

    # LETRERITO HECHO A MANO: "CIRCO" CON UNA ESTRELLA
    letrero = pygame.Rect(PUERTA.centerx - 14, PUERTA.y + 34, 28, 14)
    pygame.draw.rect(capa, (232, 220, 186), letrero)
    pygame.draw.rect(capa, COLOR_CONTORNO, letrero, 1)
    for k in range(4):
        pygame.draw.line(capa, (180, 60, 60), (letrero.x + 4 + k * 5, letrero.y + 4), (letrero.x + 6 + k * 5, letrero.y + 9))

    pegar_con_contorno(lienzo, capa)

    # LA RENDIJA DE ABAJO (LA LUZ VA APARTE)
    pygame.draw.rect(lienzo, (20, 14, 10), (PUERTA.x, PUERTA.bottom - 3, PUERTA.width, 3))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    dibujar_descanso(lienzo)
    dibujar_puerta(lienzo)

    # CORALINE CON LA OREJA PEGADA A LA PUERTA
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 2, True)

    brillo(lienzo, VENTANITA.center, 60, (170, 180, 210), 40)
    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_rendija(lienzo: pygame.Surface, tiempo: float) -> None:

    """LUZ DEL FOCO POR DEBAJO DE LA PUERTA. CADA 2 SEGUNDOS ALGO PEQUENITO PASA Y LA TAPA."""

    pygame.draw.rect(lienzo, (255, 206, 130), (PUERTA.x + 1, PUERTA.bottom - 2, PUERTA.width - 2, 2))

    sombra_x = PUERTA.x + int((tiempo % 2) * 60)

    if sombra_x < PUERTA.right - 6:
        pygame.draw.rect(lienzo, (20, 14, 10), (sombra_x, PUERTA.bottom - 2, 6, 2))

    if "luz" not in CAPAS:
        CAPAS["luz"] = pygame.Surface((100, 30), pygame.SRCALPHA)
        brillo(CAPAS["luz"], (50, 15), 40, (255, 206, 130), 60)

    lienzo.blit(CAPAS["luz"], (PUERTA.centerx - 50, PUERTA.bottom - 12))


def dibujar_notas(lienzo: pygame.Surface, tiempo: float) -> None:

    """NOTITAS MUSICALES QUE SALEN POR LA RENDIJA Y SUBEN HACIA LA OREJA DE CORALINE."""

    for k in range(4):

        fase = (tiempo * 0.35 + k / 4) % 1
        x = PUERTA.x + 10 + k * 10 - int(fase * 30) + int(math.sin(tiempo * 3 + k) * 3)
        y = PUERTA.bottom - 6 - int(fase * 110)
        color = mezclar((250, 230, 170), (138, 112, 76), fase)

        pygame.draw.rect(lienzo, color, (x, y, 3, 2))
        pygame.draw.line(lienzo, color, (x + 2, y), (x + 2, y - 6))
        pygame.draw.line(lienzo, color, (x + 2, y - 6), (x + 4, y - 4))


def dibujar_gotas(lienzo: pygame.Surface, tiempo: float) -> None:

    """LAS PRIMERAS GOTAS DE LLUVIA QUE ESCURREN POR EL VIDRIO DE LA VENTANITA."""

    for k in range(5):

        x = VENTANITA.x + 3 + (k * 7) % (VENTANITA.width - 4)
        y = VENTANITA.y + int((tiempo * 14 + k * 9) % VENTANITA.height)

        lienzo.set_at((x, y), (200, 214, 236))
        lienzo.set_at((x, min(y + 1, VENTANITA.bottom - 1)), (170, 186, 214))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_gotas(lienzo, tiempo)
    dibujar_rendija(lienzo, tiempo)
    dibujar_notas(lienzo, tiempo)

    mostrar(ventana, lienzo)
