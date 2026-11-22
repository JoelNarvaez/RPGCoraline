"""FONDO DIBUJADO CON CODIGO: ALGO SE ARRASTRA DEBAJO DE LOS MUEBLES.

Otra vez el salon de verdad (salon_puerta.py), unos dias despues, ya de
noche y con la lampara prendida. Todo parece normal, pero no lo es: debajo
del sofa se asoman y se esconden unas puntitas blancas de unas rojas, se oyen
golpecitos en el piso ("tic, tic") y algo hace un bulto que avanza por debajo
del tapete. Coraline lo mira desde la orilla, con un signo de pregunta: sabe
que algo cruzo la puerta antes de que se cerrara. Se usa en cap12_n04 y en su
rama cap12_r04.

Lo que se mueve: las puntitas de los dedos, los "tic" del piso, el bulto
debajo del tapete, la luz de la lampara y el signo de pregunta.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mezclar, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_puerta

Y_PISO = salon_puerta.Y_PISO
SOFA = pygame.Rect(318, Y_PISO - 52, 132, 52)
HUECO = pygame.Rect(SOFA.x + 6, Y_PISO - 9, SOFA.width - 12, 9)       # lo oscuro debajo del sofa
TAPETE = pygame.Rect(440, Y_PISO + 12, 170, 26)
LAMPARA = (300, 196)
X_CORALINE = 600

CAPAS = {}


def dibujar_sofa(lienzo: pygame.Surface) -> None:

    """SOFA DE TRES COJINES CON PATAS ALTAS (DEBAJO QUEDA UN HUECO OSCURO)."""

    capa = capa_vacia()
    tela = (58, 68, 92)
    sombra = (40, 48, 68)
    pygame.draw.rect(capa, tela, (SOFA.x + 6, SOFA.y, SOFA.width - 12, 26), border_top_left_radius=10,
                     border_top_right_radius=10)
    pygame.draw.rect(capa, sombra, (SOFA.x, SOFA.y + 16, 14, 28), border_radius=5)
    pygame.draw.rect(capa, sombra, (SOFA.right - 14, SOFA.y + 16, 14, 28), border_radius=5)
    for k in range(3):
        cojin = pygame.Rect(SOFA.x + 14 + k * 35, SOFA.y + 24, 34, 14)
        pygame.draw.rect(capa, mezclar(tela, (255, 255, 255), 0.1), cojin, border_radius=4)
        pygame.draw.rect(capa, sombra, cojin, 1, border_radius=4)
    pygame.draw.rect(capa, sombra, (SOFA.x + 2, SOFA.y + 38, SOFA.width - 4, 6))
    for x in [SOFA.x + 6, SOFA.right - 9]:
        pygame.draw.rect(capa, (80, 54, 40), (x, Y_PISO - 9, 3, 9))
    pegar_con_contorno(lienzo, capa)

    pygame.draw.rect(lienzo, (8, 10, 14), HUECO)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    salon_puerta.dibujar_pared(lienzo)
    salon_puerta.dibujar_piso(lienzo)
    salon_puerta.dibujar_cocina(lienzo, False)
    salon_puerta.dibujar_puerta(lienzo)

    # LAMPARA DE PIE JUNTO AL SOFA
    pygame.draw.line(lienzo, (40, 34, 30), (LAMPARA[0], Y_PISO), (LAMPARA[0], LAMPARA[1]), 2)
    pygame.draw.line(lienzo, (40, 34, 30), (LAMPARA[0] - 9, Y_PISO), (LAMPARA[0] + 9, Y_PISO), 2)
    pygame.draw.polygon(lienzo, (230, 200, 150), [(LAMPARA[0] - 12, LAMPARA[1]), (LAMPARA[0] + 12, LAMPARA[1]),
                                                  (LAMPARA[0] + 7, LAMPARA[1] - 20), (LAMPARA[0] - 7, LAMPARA[1] - 20)])

    # DE NOCHE: TODO MAS OSCURO, SOLO LA LAMPARA ALUMBRA
    lienzo.fill((120, 130, 160), special_flags=pygame.BLEND_MULT)
    capa = pygame.Surface((ANCHO, ALTO))
    brillo(capa, LAMPARA, 160, (110, 80, 40), 255)
    lienzo.blit(capa, (0, 0), special_flags=pygame.BLEND_ADD)

    # EL TAPETE (EL BULTO SE DIBUJA APARTE)
    pygame.draw.ellipse(lienzo, (120, 70, 60), TAPETE)
    pygame.draw.ellipse(lienzo, (160, 110, 80), TAPETE.inflate(-14, -8), 2)

    dibujar_sofa(lienzo)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, False)
    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_dedos(lienzo: pygame.Surface, tiempo: float) -> None:

    """PUNTITAS DE DEDOS BLANCOS CON UNAS ROJAS QUE SE ASOMAN DEBAJO DEL SOFA Y TAMBORILEAN."""

    fase = tiempo % 5
    if fase > 3:
        return

    asomado = min(fase, 3 - fase, 0.6) / 0.6
    x = HUECO.x + 40 + int(math.sin(tiempo * 0.7) * 20)
    for k in range(4):
        golpe = 1 if int(tiempo * 8 + k) % 4 == 0 else 0
        dedo_x = x + k * 5
        y = HUECO.bottom - 1 - golpe
        largo = int(asomado * 5)
        if largo <= 0:
            continue
        pygame.draw.line(lienzo, personajes.MANO_HUESO, (dedo_x, HUECO.y + 2), (dedo_x, y), 2)
        lienzo.set_at((dedo_x, y), personajes.MANO_UNAS)
        lienzo.set_at((dedo_x + 1, y), personajes.MANO_UNAS)


def dibujar_tic(lienzo: pygame.Surface, tiempo: float) -> None:

    """LOS GOLPECITOS EN EL PISO: "TIC" EN LETRITAS QUE SALTAN Y SE BORRAN."""

    letras = {"t": [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (1, 3)], "i": [(0, 0), (0, 2), (0, 3)],
              "c": [(1, 1), (2, 1), (0, 2), (1, 3), (2, 3)]}

    for k, (x, y) in enumerate([(HUECO.x + 20, Y_PISO - 30), (HUECO.right - 10, Y_PISO - 20), (TAPETE.x + 70, Y_PISO + 2)]):
        fase = (tiempo * 1.3 + k * 0.37) % 1
        if fase > 0.5:
            continue
        sube = int(fase * 10)
        color = mezclar((240, 236, 220), (60, 70, 90), fase * 2)
        px = x
        for letra in "tic":
            for dx, dy in letras[letra]:
                pygame.draw.rect(lienzo, color, (px + dx * 2, y - sube + dy * 2, 2, 2))
            px = px + 8


def dibujar_bulto(lienzo: pygame.Surface, tiempo: float) -> None:

    """ALGO SE ARRASTRA DEBAJO DEL TAPETE: UN BULTO QUE VA DE UN LADO A OTRO."""

    avance = (math.sin(tiempo * 0.6) + 1) / 2
    x = TAPETE.x + 24 + int(avance * (TAPETE.width - 48))
    y = TAPETE.centery
    pygame.draw.ellipse(lienzo, (150, 92, 76), (x - 9, y - 7, 18, 9))
    pygame.draw.arc(lienzo, (190, 130, 100), (x - 9, y - 7, 18, 9), 0.3, 2.8, 1)
    pygame.draw.ellipse(lienzo, (70, 40, 36), (x - 9, y, 18, 4))


def dibujar_pregunta(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN SIGNO DE PREGUNTA SOBRE CORALINE, QUE SE MECE."""

    x = X_CORALINE - 2 + int(math.sin(tiempo * 2) * 2)
    y = Y_PISO - 112
    color = (250, 236, 170)
    pygame.draw.arc(lienzo, COLOR_CONTORNO, (x - 4, y - 1, 10, 10), -1.3, 3.2, 3)
    pygame.draw.arc(lienzo, color, (x - 4, y - 1, 10, 10), -1.3, 3.2, 2)
    pygame.draw.line(lienzo, color, (x + 1, y + 8), (x + 1, y + 11), 2)
    pygame.draw.rect(lienzo, color, (x, y + 14, 2, 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_dedos(lienzo, tiempo)
    dibujar_bulto(lienzo, tiempo)
    dibujar_tic(lienzo, tiempo)
    dibujar_pregunta(lienzo, tiempo)

    mostrar(ventana, lienzo)
