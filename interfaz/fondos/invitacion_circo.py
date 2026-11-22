"""FONDO DIBUJADO CON CODIGO: EL ANCIANO DEL ATICO LA INVITA AL CIRCO.

Al dia siguiente, temprano, empieza la escuela. Junto a la escalera de afuera
de la casa rosa de verdad (tablas rosas y ventanas blancas, como en
regreso_niebla.py), el anciano del atico (el mismo de atico_ratones.py,
cap. 2) detiene a Coraline: levanta su papel, que ahora es la invitacion, y
le dice que los ratones ya tienen listo el circo y que ella es su invitada de
honor. Los ratones desfilan por el barandal con banderitas. Coraline lleva su
mochila de la escuela. Es de manana, hay sol y todo tiene color otra vez.
Se usa en cap13_n05 y en su rama cap13_r05.

Lo que se mueve: los ratones que desfilan, el confeti, las notitas del circo,
el anciano que parpadea y la luz de la manana.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mezclar, degradado, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import atico_ratones
from interfaz.fondos import regreso_niebla

Y_PISO = atico_ratones.Y_PISO
CORRIMIENTO = 54                             # el anciano se dibuja 54 pixeles mas a la derecha que en el atico
X_ANCIANO = atico_ratones.X_ANCIANO + CORRIMIENTO
X_CORALINE = 466

# LA ESCALERA DE AFUERA: SUBE DE IZQUIERDA A DERECHA DETRAS DE ELLOS
ESCALERA_INICIO = (330, Y_PISO)
ESCALERA_FIN = (640, 120)

CAPAS = {}


def punto_barandal(t: float) -> tuple:

    """UN PUNTO DEL BARANDAL (t = 0 ABAJO, 1 ARRIBA)."""

    x = ESCALERA_INICIO[0] + (ESCALERA_FIN[0] - ESCALERA_INICIO[0]) * t
    y = ESCALERA_INICIO[1] + (ESCALERA_FIN[1] - ESCALERA_INICIO[1]) * t - 30
    return (int(x), int(y))


def dibujar_pared(lienzo: pygame.Surface) -> None:

    """EL COSTADO DE LA CASA ROSA: TABLAS, UNA VENTANA BLANCA Y, A LA IZQUIERDA, EL CIELO DE LA MANANA."""

    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_PISO), (150, 200, 240), (236, 230, 210), 10)
    brillo(lienzo, (120, 40), 140, (255, 250, 220), 120)

    pared = pygame.Rect(250, 0, ANCHO - 250, Y_PISO)
    pygame.draw.rect(lienzo, regreso_niebla.COLOR_ROSA, pared)
    for y in range(4, Y_PISO, 7):
        pygame.draw.line(lienzo, regreso_niebla.COLOR_ROSA_RAYA, (pared.x, y), (pared.right, y))
    pygame.draw.rect(lienzo, regreso_niebla.COLOR_ROSA_SOMBRA, (pared.x, 0, 8, Y_PISO))
    pygame.draw.rect(lienzo, regreso_niebla.COLOR_BLANCO, (pared.x - 4, 0, 6, Y_PISO))

    regreso_niebla.ventana_blanca(lienzo, (300, 120, 40, 56), False)
    regreso_niebla.ventana_blanca(lienzo, (430, 40, 40, 56), False)

    # EL PASTO Y EL CAMINO DE PIEDRAS
    degradado(lienzo, pygame.Rect(0, Y_PISO, ANCHO, ALTO - Y_PISO), (120, 170, 90), (80, 120, 60), 4)
    for x in range(20, ANCHO, 46):
        pygame.draw.ellipse(lienzo, (190, 180, 166), (x, Y_PISO + 14 + (x // 46) % 2 * 8, 30, 10))
        pygame.draw.ellipse(lienzo, (150, 140, 128), (x, Y_PISO + 14 + (x // 46) % 2 * 8, 30, 10), 1)


def dibujar_escalera(lienzo: pygame.Surface) -> None:

    """LA ESCALERA DE MADERA PINTADA DE BLANCO QUE SUBE AL DEPARTAMENTO DEL ATICO."""

    pasos = 16
    for k in range(pasos):
        t = k / pasos
        x = int(ESCALERA_INICIO[0] + (ESCALERA_FIN[0] - ESCALERA_INICIO[0]) * t)
        y = int(ESCALERA_INICIO[1] + (ESCALERA_FIN[1] - ESCALERA_INICIO[1]) * t)
        pygame.draw.rect(lienzo, (226, 220, 214), (x, y - 4, 22, 4))
        pygame.draw.rect(lienzo, (170, 160, 156), (x, y, 22, 8))
    pygame.draw.line(lienzo, (150, 140, 136), (ESCALERA_INICIO[0], ESCALERA_INICIO[1] + 8),
                     (ESCALERA_FIN[0], ESCALERA_FIN[1] + 8), 3)

    # BARANDAL CON BARROTES
    for k in range(17):
        x, y = punto_barandal(k / 16)
        pygame.draw.line(lienzo, (240, 236, 230), (x, y), (x, y + 28), 2)
    pygame.draw.line(lienzo, COLOR_CONTORNO, punto_barandal(0), punto_barandal(1), 5)
    pygame.draw.line(lienzo, (246, 242, 236), punto_barandal(0), punto_barandal(1), 3)


def dibujar_mochila(lienzo: pygame.Surface) -> None:

    """LA MOCHILA ROJA DE LA ESCUELA EN LA ESPALDA DE CORALINE (QUE MIRA A LA DERECHA)."""

    capa = capa_vacia()
    mochila = pygame.Rect(X_CORALINE - 22, Y_PISO - 62, 14, 22)
    pygame.draw.rect(capa, (190, 60, 60), mochila, border_radius=4)
    pygame.draw.rect(capa, (150, 40, 44), (mochila.x, mochila.y + 12, mochila.width, 8), border_radius=3)
    pygame.draw.line(capa, (240, 200, 90), (mochila.x + 3, mochila.y + 15), (mochila.right - 4, mochila.y + 15))
    pegar_con_contorno(lienzo, capa)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    dibujar_pared(lienzo)
    dibujar_escalera(lienzo)

    # EL ANCIANO DEL ATICO, CON SU PAPEL (LA INVITACION) EN ALTO
    anciano = capa_vacia()
    atico_ratones.dibujar_anciano(anciano)
    lienzo.blit(anciano, (CORRIMIENTO, 0))

    dibujar_mochila(lienzo)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    # LUZ DE LA MANANA
    brillo(lienzo, (240, 60), 220, (255, 240, 200), 40)
    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_desfile(lienzo: pygame.Surface, tiempo: float) -> None:

    """LOS RATONES DEL CIRCO BAJAN POR EL BARANDAL EN FILA, CON BANDERITAS DE RAYAS."""

    # SOLO EN EL TRAMO DEL BARANDAL QUE QUEDA A LA IZQUIERDA DEL ANCIANO
    for k in range(5):
        t = 0.56 - (tiempo * 0.04 + k * 0.09) % 0.5
        x, y = punto_barandal(t)
        atico_ratones.dibujar_raton(lienzo, x, y - 1, False)
        if k % 2 == 0:
            pygame.draw.line(lienzo, (60, 50, 40), (x + 1, y - 6), (x + 1, y - 13))
            for i in range(3):
                color = (200, 50, 50) if i % 2 == 0 else (240, 236, 220)
                pygame.draw.rect(lienzo, color, (x + 2 + i * 2, y - 13, 2, 4))


def dibujar_raton_hombro(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN RATON EN EL HOMBRO DEL ANCIANO, CON UN TAMBORCITO."""

    x, y = atico_ratones.HOMBRO_ANCIANO
    x = x + CORRIMIENTO
    atico_ratones.dibujar_raton(lienzo, x, y, False)
    golpe = int(tiempo * 4) % 2
    pygame.draw.rect(lienzo, (200, 60, 60), (x - 8, y - 4, 5, 4))
    pygame.draw.line(lienzo, (240, 220, 180), (x - 6, y - 6 - golpe), (x - 4, y - 4), 1)


def dibujar_confeti(lienzo: pygame.Surface, tiempo: float) -> None:

    """CONFETI QUE CAE DESPACITO ALREDEDOR DE LA INVITACION."""

    colores = [(240, 90, 90), (250, 210, 80), (110, 170, 240), (150, 220, 140), (230, 140, 220)]
    for k in range(22):
        x = 430 + (k * 37) % 200 + int(math.sin(tiempo * 2 + k) * 4)
        y = int((tiempo * 18 + k * 23) % 240) + 20
        lienzo.set_at((x, y), colores[k % 5])
        lienzo.set_at((x + 1, y + (k % 2)), colores[k % 5])


def dibujar_ojos(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL ANCIANO PARPADEA (SUS OJOS DE SIEMPRE, CORRIDOS AL NUEVO LUGAR)."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    atico_ratones.dibujar_ojos_anciano(capa, tiempo)
    lienzo.blit(capa, (CORRIMIENTO, 0))


def dibujar_notas(lienzo: pygame.Surface, tiempo: float) -> None:

    """NOTITAS DE MUSICA DE CIRCO QUE SALEN DEL TAMBORCITO."""

    x0, y0 = atico_ratones.HOMBRO_ANCIANO
    for k in range(3):
        fase = (tiempo * 0.6 + k / 3) % 1
        x = x0 + CORRIMIENTO - 10 - int(fase * 30)
        y = y0 - 10 - int(fase * 30) + int(math.sin(fase * 8) * 3)
        color = mezclar((120, 60, 140), (220, 200, 240), fase)
        pygame.draw.circle(lienzo, color, (x, y), 2)
        pygame.draw.line(lienzo, color, (x + 2, y), (x + 2, y - 6))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_ojos(lienzo, tiempo)
    dibujar_desfile(lienzo, tiempo)
    dibujar_raton_hombro(lienzo, tiempo)
    dibujar_notas(lienzo, tiempo)
    dibujar_confeti(lienzo, tiempo)

    mostrar(ventana, lienzo)
