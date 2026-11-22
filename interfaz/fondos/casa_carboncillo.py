"""FONDO DIBUJADO CON CODIGO: LA CASA YA ES UN GARABATO DE CARBONCILLO.

El otro mundo se aplasta cada vez mas: la casa rosa (la de exterior_gato.py,
cap. 4) ya no parece una foto sino un dibujo a carboncillo sobre papel. Las
lineas tiemblan y se vuelven a trazar solas (como dibujo animado a mano), el
pasto y el cielo son rayones, y la puerta tambien es un dibujo. Lo unico con
color es Coraline, con el gato en brazos y las tres canicas, empujando la
puerta. Se usa en cap10_n05.

Lo que se mueve: todas las lineas, que "hierven" (se redibujan un poco
distinto cinco veces por segundo), la puerta dibujada que cede al empujarla,
manchas de carbon que se corren y el gato.
"""

import math
import random

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mezclar, mostrar
from interfaz.fondos import personajes

Y_PISO = 304
X_CORALINE = 476
PUERTA = pygame.Rect(492, 222, 34, Y_PISO - 222)

COLOR_PAPEL = (232, 226, 212)
COLOR_CARBON = (46, 42, 46)
COLOR_CARBON_SUAVE = (120, 114, 112)

# LAS LINEAS DE LA CASA: (DESDE, HASTA). SE TRAZAN DOS VECES, UN POCO CHUECAS.
LINEAS_CASA = [
    # CUERPO DE LA CASA
    ((332, 172), (632, 172)), ((332, 172), (332, Y_PISO)), ((632, 172), (632, Y_PISO)),
    ((300, Y_PISO), (640, Y_PISO)),
    # TECHO GRANDE Y EL TECHITO DEL FRENTE
    ((312, 174), (470, 98)), ((470, 98), (652, 174)),
    ((440, 172), (486, 132)), ((486, 132), (532, 172)),
    # CHIMENEAS
    ((372, 150), (372, 112)), ((372, 112), (390, 112)), ((390, 112), (390, 142)),
    ((566, 130), (566, 100)), ((566, 100), (582, 100)), ((582, 100), (582, 138)),
    # PORCHE: COLUMNAS Y ESCALON
    ((480, 214), (538, 214)), ((482, 214), (482, Y_PISO)), ((536, 214), (536, Y_PISO)),
    ((474, Y_PISO - 6), (544, Y_PISO - 6)),
]

VENTANAS = [pygame.Rect(350, 198, 30, 40), pygame.Rect(400, 198, 30, 40), pygame.Rect(570, 198, 30, 40),
            pygame.Rect(472, 146, 14, 18), pygame.Rect(490, 146, 14, 18)]

CAPAS = {}


# --------------------------------------------------
# HERRAMIENTAS DE CARBONCILLO
# --------------------------------------------------

def trazo(lienzo: pygame.Surface, a: tuple, b: tuple, azar: random.Random, color: tuple, temblor: int) -> None:

    """UNA LINEA A MANO: DOS PASADAS, CADA UNA UN POCO CHUECA, Y LAS PUNTAS SE PASAN DE LARGO."""

    for pasada in range(2):
        desvio = [azar.randint(-temblor, temblor) for _ in range(4)]
        largo = math.dist(a, b)
        sobra = 2 + azar.randint(0, 3)
        dx = (b[0] - a[0]) / max(largo, 1) * sobra
        dy = (b[1] - a[1]) / max(largo, 1) * sobra
        inicio = (a[0] - dx + desvio[0], a[1] - dy + desvio[1])
        fin = (b[0] + dx + desvio[2], b[1] + dy + desvio[3])
        medio = ((inicio[0] + fin[0]) / 2 + azar.randint(-1, 1), (inicio[1] + fin[1]) / 2 + azar.randint(-1, 1))
        tono = color if pasada == 0 else mezclar(color, COLOR_PAPEL, 0.35)
        pygame.draw.lines(lienzo, tono, False, [inicio, medio, fin], 2 if pasada == 0 else 1)


def rayado(lienzo: pygame.Surface, rect: pygame.Rect, azar: random.Random, color: tuple, separacion: int) -> None:

    """SOMBREADO DE RAYITAS DIAGONALES DENTRO DE UN RECTANGULO."""

    for x in range(rect.x - rect.height, rect.right, separacion):
        a = (max(x, rect.x), rect.bottom - max(0, rect.x - x))
        b = (min(x + rect.height, rect.right), rect.y + max(0, x + rect.height - rect.right))
        a = (a[0] + azar.randint(-1, 1), a[1])
        pygame.draw.line(lienzo, color, a, b)


# --------------------------------------------------
# PARTE FIJA: EL PAPEL
# --------------------------------------------------

def crear_papel() -> pygame.Surface:

    """PAPEL CREMA CON GRANITO Y MANCHAS DE CARBON CORRIDO EN LAS ORILLAS."""

    papel = pygame.Surface((ANCHO, ALTO))
    papel.fill(COLOR_PAPEL)
    azar = random.Random(4)

    for _ in range(2600):
        x = azar.randrange(ANCHO)
        y = azar.randrange(ALTO)
        papel.set_at((x, y), mezclar(COLOR_PAPEL, (150, 140, 130), azar.random() * 0.5))

    # LAS ORILLAS ESTAN TIZNADAS DE CARBON (COMO CUANDO SE LIMPIA LA MANO EN EL PAPEL)
    tizne = pygame.Surface((160, 90), pygame.SRCALPHA)
    for y in range(90):
        for x in range(160):
            d = math.sqrt(((x - 80) / 80) ** 2 * 0.8 + ((y - 45) / 45) ** 2 * 0.6)
            alfa = int(max(0.0, d - 0.55) * 300)
            tizne.set_at((x, y), (40, 36, 40, min(alfa, 170)))
    papel.blit(pygame.transform.smoothscale(tizne, (ANCHO, ALTO)), (0, 0))

    return papel


# --------------------------------------------------
# LO QUE SE MUEVE (TODO HIERVE)
# --------------------------------------------------

def dibujar_dibujo(lienzo: pygame.Surface, cuadro: int) -> None:

    """LA CASA, LOS ARBOLES Y EL PASTO, TRAZADOS OTRA VEZ EN CADA CUADRO (5 POR SEGUNDO)."""

    azar = random.Random(cuadro)

    # CIELO: UNOS REMOLINOS DE NUBE
    for cx, cy in [(390, 50), (560, 40), (250, 70)]:
        puntos = []
        for k in range(18):
            angulo = k * 0.7
            radio = 6 + k * 0.9
            puntos.append((cx + math.cos(angulo) * radio * 1.6 + azar.randint(-1, 1),
                           cy + math.sin(angulo) * radio * 0.6 + azar.randint(-1, 1)))
        pygame.draw.lines(lienzo, COLOR_CARBON_SUAVE, False, puntos)

    # ARBOLES DE GARABATO A LA IZQUIERDA
    for cx, alto in [(232, 120), (278, 90)]:
        trazo(lienzo, (cx, Y_PISO), (cx, Y_PISO - alto + 30), azar, COLOR_CARBON, 1)
        puntos = []
        for k in range(56):
            angulo = k * 0.62
            radio = 12 + (k * 7) % 9
            puntos.append((cx + math.cos(angulo) * radio * 1.3 + azar.randint(-2, 2),
                           Y_PISO - alto + 10 + math.sin(angulo) * radio + azar.randint(-2, 2)))
        pygame.draw.lines(lienzo, COLOR_CARBON_SUAVE, False, puntos)

    # PASTO: RAYONES CORTOS
    for k in range(70):
        x = 150 + (k * 37) % 490 + azar.randint(-2, 2)
        y = Y_PISO + 4 + (k * 13) % 50
        pygame.draw.line(lienzo, COLOR_CARBON_SUAVE, (x, y), (x + 5, y - 3 - azar.randint(0, 2)))

    # EL TECHO VA SOMBREADO CON RAYITAS
    techo = pygame.Rect(330, 120, 290, 50)
    rayado(lienzo, techo.clip(pygame.Rect(320, 140, 320, 32)), azar, mezclar(COLOR_CARBON_SUAVE, COLOR_PAPEL, 0.3), 5)

    for a, b in LINEAS_CASA:
        trazo(lienzo, a, b, azar, COLOR_CARBON, 1)

    for ventana in VENTANAS:
        trazo(lienzo, ventana.topleft, ventana.topright, azar, COLOR_CARBON, 1)
        trazo(lienzo, ventana.topright, ventana.bottomright, azar, COLOR_CARBON, 1)
        trazo(lienzo, ventana.bottomright, ventana.bottomleft, azar, COLOR_CARBON, 1)
        trazo(lienzo, ventana.bottomleft, ventana.topleft, azar, COLOR_CARBON, 1)
        pygame.draw.line(lienzo, COLOR_CARBON_SUAVE, ventana.midtop, ventana.midbottom)
        rayado(lienzo, ventana.inflate(-6, -6), azar, mezclar(COLOR_CARBON, COLOR_PAPEL, 0.5), 3)


def dibujar_puerta(lienzo: pygame.Surface, tiempo: float, cuadro: int) -> None:

    """LA PUERTA TAMBIEN ES UN DIBUJO: CORALINE LA EMPUJA Y SE ABRE HACIA ADENTRO (SE ANGOSTA)."""

    azar = random.Random(cuadro + 999)
    abre = (math.sin(tiempo * 0.8) + 1) / 2 * 0.6
    ancho = int(PUERTA.width * (1 - abre))

    # LO DE ADENTRO: UN HUECO NEGRO DE CARBON APRETADO
    hueco = pygame.Rect(PUERTA.x + ancho, PUERTA.y, PUERTA.width - ancho, PUERTA.height)
    if hueco.width > 1:
        pygame.draw.rect(lienzo, (30, 26, 30), hueco)

    hoja = pygame.Rect(PUERTA.x, PUERTA.y, max(ancho, 2), PUERTA.height)
    pygame.draw.rect(lienzo, COLOR_PAPEL, hoja)
    trazo(lienzo, hoja.topleft, hoja.topright, azar, COLOR_CARBON, 1)
    trazo(lienzo, hoja.topright, hoja.bottomright, azar, COLOR_CARBON, 1)
    trazo(lienzo, hoja.topleft, hoja.bottomleft, azar, COLOR_CARBON, 1)
    rayado(lienzo, hoja.inflate(-8, -10), azar, COLOR_CARBON_SUAVE, 4)
    pygame.draw.circle(lienzo, COLOR_CARBON, (hoja.right - 5, hoja.centery), 2)


def dibujar_coraline(lienzo: pygame.Surface, tiempo: float) -> None:

    """CORALINE A TODO COLOR CON EL GATO EN BRAZOS, PEGADA A LA PUERTA. LA UNICA COSA DE VERDAD."""

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    personajes.dibujar_gato_en_brazos(lienzo, X_CORALINE, Y_PISO, True, tiempo)


def dibujar_manchas(lienzo: pygame.Surface, tiempo: float) -> None:

    """POLVO DE CARBON QUE CAE DE LAS LINEAS, COMO SI ALGUIEN ESTUVIERA BORRANDO."""

    for k in range(24):
        x = 320 + (k * 53) % 320
        y = 100 + int((tiempo * 10 + k * 17) % 200)
        lienzo.set_at((x + int(math.sin(tiempo + k) * 3), y), COLOR_CARBON_SUAVE)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "papel" not in CAPAS:
        CAPAS["papel"] = crear_papel()

    tiempo = pygame.time.get_ticks() / 1000
    cuadro = int(tiempo * 5)

    lienzo = CAPAS["papel"].copy()

    dibujar_dibujo(lienzo, cuadro)
    dibujar_puerta(lienzo, tiempo, cuadro)
    dibujar_manchas(lienzo, tiempo)
    dibujar_coraline(lienzo, tiempo)

    mostrar(ventana, lienzo)
