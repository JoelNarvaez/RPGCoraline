"""FONDO DIBUJADO CON CODIGO: UNA PATITA DE ESCARABAJO Y UNOS DEDOS DEMASIADO LARGOS.

Muy de cerca, con el pasillo rojizo de escarabajo_espejo.py desenfocado
atras: la mano palida de la otra madre agarra con fuerza el brazo de
Coraline (la manga amarilla del impermeable). Sus dedos son demasiado
largos: le dan la vuelta al brazo y les sobra. En un circulo de acercamiento
se ve su boca, sonriendo, con una patita de escarabajo en la comisura que se
limpia con la lengua. Se usa en cap06_r05.

Tambien aqui esta crear_fondo_cerca() y dibujar_mano(), que usa
mordida_cera.py (cap06_r18).

Lo que se mueve: los dedos aprietan (se cierran un poquito), la patita se
mueve y la luz roja late.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, orillas_oscuras, mostrar
from interfaz.fondos import escarabajo_espejo
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

PIEL = personajes.OTRA_PIEL
PIEL_SOMBRA = personajes.OTRA_PIEL_SOMBRA
VESTIDO = personajes.OTRA_VESTIDO
LUPA = (560, 78, 54)                     # centro y radio del circulo con la boca

CAPAS = {}


# --------------------------------------------------
# PARTES COMPARTIDAS CON mordida_cera.py
# --------------------------------------------------

def crear_fondo_cerca() -> pygame.Surface:

    """EL PASILLO ROJIZO DE escarabajo_espejo.py, DE CERCA, DESENFOCADO Y OSCURO."""

    lienzo = escarabajo_espejo.crear_fijo().copy()
    lienzo = detalles_ramas.camara(lienzo, 420, 70, 220)
    detalles_ramas.borroso(lienzo, pygame.Rect(0, 0, ANCHO, ALTO), 8)
    detalles_ramas.oscurecer(lienzo, (40, 6, 14, 120))

    return lienzo


def dibujar_mano(lienzo: pygame.Surface, muneca: tuple, angulo: float, largo: int, cierre: float) -> None:

    """LA MANO PALIDA CON CINCO DEDOS LARGUISIMOS Y PUNTIAGUDOS. muneca ES DONDE EMPIEZA LA PALMA;
    angulo HACIA DONDE APUNTA; cierre (0 A 1) QUE TANTO SE DOBLAN LOS DEDOS."""

    dx, dy = math.cos(angulo), math.sin(angulo)
    nx, ny = -dy, dx

    palma = [(muneca[0] + nx * 14, muneca[1] + ny * 14), (muneca[0] - nx * 14, muneca[1] - ny * 14),
             (muneca[0] - nx * 16 + dx * 34, muneca[1] - ny * 16 + dy * 34),
             (muneca[0] + nx * 16 + dx * 34, muneca[1] + ny * 16 + dy * 34)]
    pygame.draw.polygon(lienzo, COLOR_CONTORNO, palma)
    pygame.draw.polygon(lienzo, PIEL, [(x + (muneca[0] - x) * 0.06, y + (muneca[1] - y) * 0.06) for x, y in palma])

    for i in range(5):
        k = (i - 2) / 2
        base = (muneca[0] + dx * 32 + nx * k * 14, muneca[1] + dy * 32 + ny * k * 14)
        puntos = [base]
        doblez = (0.9 + cierre * 0.5) * (1 if i > 0 else -0.6)
        for paso in range(1, 6):
            t = paso / 5
            giro = angulo + doblez * t * 1.2
            ultimo = puntos[-1]
            puntos.append((ultimo[0] + math.cos(giro) * largo / 5, ultimo[1] + math.sin(giro) * largo / 5))
        pygame.draw.lines(lienzo, COLOR_CONTORNO, False, puntos, 7)
        pygame.draw.lines(lienzo, PIEL, False, puntos, 5)
        pygame.draw.circle(lienzo, (150, 30, 40), (int(puntos[-1][0]), int(puntos[-1][1])), 3)


# --------------------------------------------------
# ESTA ESCENA
# --------------------------------------------------

def dibujar_brazo_coraline(lienzo: pygame.Surface) -> None:

    """LA MANGA AMARILLA DEL IMPERMEABLE QUE CRUZA LA PANTALLA EN DIAGONAL."""

    manga = [(ANCHO + 10, 250), (ANCHO + 10, 330), (430, 250), (430, 196)]
    pygame.draw.polygon(lienzo, COLOR_CONTORNO, [(x, y + 2) for x, y in manga])
    pygame.draw.polygon(lienzo, (232, 190, 52), manga)
    pygame.draw.line(lienzo, (186, 140, 30), (ANCHO, 312), (432, 244), 8)
    pygame.draw.line(lienzo, (250, 222, 110), (ANCHO, 258), (432, 200), 3)


def crear_lupa() -> pygame.Surface:

    """EL CIRCULO CON LA BOCA DE LA OTRA MADRE (personajes.py AGRANDADA 4 VECES)."""

    x = 300
    ojos = personajes.ojos_otra_madre(x)
    boca_y = ojos[0][1] + 6
    recorte = pygame.Rect(x - 14, boca_y - 16, 28, 28)

    cara = detalles_ramas.acercar(lambda capa: personajes.dibujar_otra_madre(capa, x, "normal"), recorte, 4)
    redonda = pygame.Surface(cara.get_size(), pygame.SRCALPHA)
    pygame.draw.circle(redonda, (255, 255, 255, 255), (56, 56), LUPA[2])
    cara.blit(redonda, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)

    return cara


def crear_fijo() -> pygame.Surface:

    lienzo = crear_fondo_cerca().copy()

    # EL BRAZO DE LA OTRA MADRE (VESTIDO OSCURO) QUE BAJA DESDE ARRIBA
    pygame.draw.line(lienzo, COLOR_CONTORNO, (470, -10), (500, 150), 30)
    pygame.draw.line(lienzo, VESTIDO, (470, -10), (500, 150), 26)

    dibujar_brazo_coraline(lienzo)

    x, y, r = LUPA
    pygame.draw.circle(lienzo, COLOR_CONTORNO, (x, y), r + 3)
    pygame.draw.circle(lienzo, (230, 210, 200), (x, y), r + 1)
    lienzo.blit(crear_lupa(), (x - 56, y - 56))

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_patita(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA PATITA NEGRA DE ESCARABAJO EN LA COMISURA, QUE SE MUEVE."""

    x, y = LUPA[0] + 16, LUPA[1] + 2
    mueve = int(math.sin(tiempo * 6) * 3)
    pygame.draw.lines(lienzo, (20, 16, 20), False, [(x, y), (x + 8, y - 6 + mueve), (x + 16, y - 2 + mueve)], 3)
    pygame.draw.line(lienzo, (20, 16, 20), (x + 8, y - 6 + mueve), (x + 6, y - 12 + mueve), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    cierre = (math.sin(tiempo * 2) + 1) / 2
    dibujar_mano(lienzo, (500, 150), 1.3, 150, cierre)
    dibujar_patita(lienzo, tiempo)

    fuerza = int(30 + math.sin(tiempo * 2) * 15)
    detalles_ramas.luz(lienzo, (500, 220), 120, (220, 40, 60), fuerza)

    mostrar(ventana, lienzo)
