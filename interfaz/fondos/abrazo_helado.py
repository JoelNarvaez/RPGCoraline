"""FONDO DIBUJADO CON CODIGO: "GRACIAS". UN ABRAZO HELADO Y UN GOLPE DEL OTRO LADO.

El salon de verdad de noche (manos_fantasma.py), de cerca, con la puerta
pequena ya cerrada. Coraline, de espaldas a la puerta, susurra "gracias": las manos de
los ninos fantasma le aprietan los hombros un momento, como un abrazo, y los
tres se van desvaneciendo hacia arriba. De pronto, algo del otro lado golpea
la puerta una vez ("TOC"): la puerta salta, sale polvo y Coraline se
sobresalta. Se usa en cap11_r15.

Lo que se mueve (ciclo de 7 s): los fantasmas que abrazan y se desvanecen
subiendo, el brillo de sus manos, el susurro y luego el golpe con su "TOC",
el polvo y el salto de la puerta.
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
X_CORALINE = PUERTA.x - 26

CAMARA_X = 220
CAMARA_Y = 140
CAMARA_ANCHO = 300

CICLO = 7.0
GOLPE = 5.0

CAPAS = {}


def dibujar_abrazo(lienzo: pygame.Surface, fase: float, tiempo: float) -> None:

    """LOS FANTASMAS SE ACERCAN, LE APRIETAN LOS HOMBROS Y SE VAN SUBIENDO HASTA DESAPARECER."""

    if fase > GOLPE:
        return

    aparece = min(1.0, fase / 1.0)
    se_va = max(0.0, (fase - 2.6) / 2.2)
    fuerza = aparece * (1 - se_va)
    sube = int(se_va * 40)

    for quien, dx, dy in [("capa", -22, -104), ("cofia", 2, -108), ("pequeno", 20, -90)]:
        hueco_espejo.dibujar_fantasma(lienzo, quien, X_CORALINE + dx, Y_PISO + dy - sube, tiempo, int(fuerza * 170))

    # LAS MANOS EN LOS HOMBROS DE CORALINE
    for lado in (-1, 1):
        hombro = (X_CORALINE + lado * 10, Y_PISO - 56 - sube // 2)
        detalles_ramas.luz(lienzo, hombro, 12, (200, 230, 255), int(fuerza * 150))
        pygame.draw.circle(lienzo, hueco_espejo.COLOR_FANTASMA, hombro, 3)

    # EL SUSURRO: ONDITAS SUAVES QUE SALEN DE CORALINE HACIA ARRIBA
    if fase < 2.4:
        detalles_ramas.ondas(lienzo, (X_CORALINE - 4, Y_PISO - 66), tiempo, (200, 220, 240), False, 2, 0.5)


def dibujar_golpe(lienzo: pygame.Surface, fase: float) -> None:

    """EL GOLPE DESDE EL OTRO LADO: "TOC", RAYITAS Y POLVO; CORALINE SE SOBRESALTA."""

    if fase < GOLPE or fase > GOLPE + 1.3:
        return

    vida = (fase - GOLPE) / 1.3
    capa = pygame.Surface((detalles_ramas.ancho_letras("TOC", 2) + 2, 12), pygame.SRCALPHA)
    detalles_ramas.letras(capa, "TOC", 1, 0, (240, 236, 226, 255), 2)
    capa.set_alpha(int(255 * (1 - vida)))
    lienzo.blit(capa, (PUERTA.centerx - capa.get_width() // 2, PUERTA.y - 22 - int(vida * 10)))

    for k in range(5):
        angulo = (k - 2) * 0.5
        inicio = (PUERTA.right + 2, PUERTA.centery + int(math.sin(angulo) * 20))
        fin = (inicio[0] + 6 + int(vida * 10), inicio[1] + int(math.sin(angulo) * (4 + vida * 8)))
        pygame.draw.line(lienzo, (230, 230, 220), inicio, fin)

    for k in range(8):
        x = PUERTA.x + (k * 9) % PUERTA.width
        y = PUERTA.bottom - int(vida * 16) - (k * 5) % 8
        lienzo.set_at((x, y), (190, 200, 196))

    if vida < 0.6:
        detalles_ramas.marca_sorpresa(lienzo, X_CORALINE, Y_PISO - 94)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fondo" not in CAPAS:
        CAPAS["fondo"] = manos_fantasma.crear_fondo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % CICLO

    lienzo = CAPAS["fondo"].copy()

    # LA PUERTA CERRADA; AL GOLPE SALTA UN PIXEL
    salta = 1 if GOLPE <= fase < GOLPE + 0.15 else 0
    manos_fantasma.dibujar_puerta(lienzo, -salta)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, False)
    dibujar_abrazo(lienzo, fase, tiempo)
    dibujar_golpe(lienzo, fase)

    lienzo = detalles_ramas.camara(lienzo, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)
    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
