"""FONDO DIBUJADO CON CODIGO: EN LA MANANA, LA LLAVE CUELGA DE LA PERILLA DE SU CUARTO.

El cuarto de Coraline de manana (valentia_gato.py), con luz clara. Coraline
se quedo dormida vigilando, sentada en el piso, con la
cabeza en las rodillas ("z"). Junto a ella, la puerta del cuarto: de la
perilla cuelga la llave negra con su cordel, meciendose, con unas
manchitas de tierra, como si alguien la hubiera regresado para burlarse.
Se usa en cap13_r08.

Lo que se mueve: la llave que se mece en la perilla y destella, las "z" de
Coraline y las motitas de polvo en la luz de la manana.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, capa_vacia, pegar_con_contorno, brillo, mostrar
from interfaz.fondos import valentia_gato
from interfaz.fondos import pozo_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import detalles_ramas

Y_PISO = valentia_gato.Y_PISO
PUERTA = pygame.Rect(492, 120, 76, Y_PISO - 120)
PERILLA = (PUERTA.x + 10, PUERTA.y + 98)
X_CORALINE = 590

CAMARA_X = 223
CAMARA_Y = 100
CAMARA_ANCHO = 400

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    valentia_gato.dibujar_cuarto(lienzo)

    # DE MANANA: MAS CLARO Y CALIDO
    capa = pygame.Surface((ANCHO, ALTO))
    capa.fill((70, 64, 40))
    lienzo.blit(capa, (0, 0), special_flags=pygame.BLEND_ADD)
    pygame.draw.rect(lienzo, (200, 220, 240), valentia_gato.VENTANA)
    brillo(lienzo, valentia_gato.VENTANA.center, 140, (255, 240, 200), 70)

    # LA PUERTA DEL CUARTO, CON SU PERILLA DORADA
    puerta = capa_vacia()
    pygame.draw.rect(puerta, (150, 110, 90), PUERTA)
    for rect in [pygame.Rect(PUERTA.x + 10, PUERTA.y + 12, PUERTA.width - 20, 64),
                 pygame.Rect(PUERTA.x + 10, PUERTA.y + 104, PUERTA.width - 20, 60)]:
        pygame.draw.rect(puerta, (124, 88, 72), rect, 2)
    pygame.draw.circle(puerta, (220, 180, 80), PERILLA, 4)
    pegar_con_contorno(lienzo, puerta)
    pygame.draw.rect(lienzo, (90, 70, 60), PUERTA.inflate(8, 4).move(0, -2), 3)

    partes_ramas.coraline_sentada(lienzo, X_CORALINE, Y_PISO + 4, True, False)
    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    # EL CORDEL Y LA LLAVE QUE SE MECEN
    mece = math.sin(tiempo * 1.8) * 0.25
    aro = (PERILLA[0] + int(math.sin(mece) * 22), PERILLA[1] + int(math.cos(mece) * 22))
    pygame.draw.line(lienzo, (230, 220, 200), PERILLA, aro)
    punta = pozo_ramas.llave(lienzo, aro, math.pi / 2 + mece, 20)
    for dx, dy in [(-2, 4), (2, 8)]:
        lienzo.set_at((aro[0] + dx, aro[1] + dy), (110, 80, 60))
    if (tiempo % 2.5) < 0.25:
        partes_ramas.chispas(lienzo, punta, 6, tiempo, (255, 250, 230), 4)

    partes_ramas.zetas(lienzo, X_CORALINE - 18, Y_PISO - 56, tiempo, False)

    for k in range(10):
        avance = (tiempo * 0.05 + k / 10) % 1
        lienzo.set_at((int(470 - avance * 80 + math.sin(tiempo + k) * 5), int(70 + avance * 200)), (255, 250, 220))

    lienzo = detalles_ramas.camara(lienzo, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)
    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
