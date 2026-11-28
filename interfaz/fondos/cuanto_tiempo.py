"""FONDO DIBUJADO CON CODIGO: "MUCHO", "MAS"... Y EL PEQUENO YA NO SE ACUERDA.

El hueco de hueco_espejo.py visto de cerca (al doble). Coraline les pregunta
cuanto tiempo llevan ahi. Contestan por turnos: el nino de la capa dice
"MUCHO", la nina de la cofia "MAS" y el pequeno no contesta: su globo sale
vacio. Entre ellos flota un reloj de arena que nunca se acaba. Se usa en
cap07_r11.

Lo que se mueve: los globos salen uno detras de otro (ciclo de 7.5 s), la
arena del reloj cae sin vaciarse y los fantasmas flotan.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = hueco_espejo.Y_PISO
X_CORALINE = 504
FANTASMAS = [("capa", 550, 190), ("cofia", 582, 196), ("pequeno", 466, 216)]
GLOBOS = [((538, 178), "MUCHO"), ((576, 166), "MÁS"), ((490, 196), "...")]
RELOJ = (560, 148)
ACERCAMIENTO = (280, 135)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    hueco_espejo.dibujar_hueco(lienzo, 0.35)

    for quien, x, y in FANTASMAS:
        detalles_ramas.luz(lienzo, (x, y + 34), 40, (190, 206, 246), 34)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    return lienzo


def dibujar_reloj(lienzo: pygame.Surface, tiempo: float) -> None:

    """RELOJ DE ARENA DE MADERA QUE FLOTA. LA ARENA CAE Y LA DE ARRIBA NUNCA SE ACABA."""

    x, y = RELOJ
    y = y + int(math.sin(tiempo * 1.2) * 2)

    capa = capa_vacia()
    madera = (120, 84, 60)
    vidrio = (170, 190, 220)

    pygame.draw.rect(capa, madera, (x - 7, y - 10, 14, 2))
    pygame.draw.rect(capa, madera, (x - 7, y + 9, 14, 2))
    pygame.draw.polygon(capa, vidrio, [(x - 5, y - 8), (x + 5, y - 8), (x + 1, y), (x - 1, y)])
    pygame.draw.polygon(capa, vidrio, [(x - 1, y + 1), (x + 1, y + 1), (x + 5, y + 8), (x - 5, y + 8)])
    pygame.draw.polygon(capa, (220, 190, 120), [(x - 4, y - 7), (x + 4, y - 7), (x + 1, y - 1), (x - 1, y - 1)])
    pygame.draw.polygon(capa, (220, 190, 120), [(x, y + 5), (x + 4, y + 8), (x - 4, y + 8)])
    pegar_con_contorno(lienzo, capa)

    # EL HILITO DE ARENA QUE CAE
    for i in range(3):
        if (int(tiempo * 10) + i) % 2 == 0:
            lienzo.set_at((x, y + 1 + i * 2), (240, 210, 140))


def dibujar_globos(lienzo: pygame.Surface, tiempo: float) -> None:

    """CADA FANTASMA CONTESTA A SU TURNO: EL GLOBO SALE Y SE QUEDA HASTA QUE SE REPITE TODO."""

    fase = tiempo % 7.5

    for i in range(len(GLOBOS)):

        if fase < 1 + i * 1.6:
            continue

        quien, x, y = FANTASMAS[i]
        boca_y = y + (46 if quien == "pequeno" else 22)
        centro, texto = GLOBOS[i]
        partes_ramas.globo_con_letras(lienzo, centro, texto, (x, boca_y))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    for i in range(len(FANTASMAS)):
        quien, x, y = FANTASMAS[i]
        alfa = 80 if quien == "pequeno" else 165
        hueco_espejo.dibujar_fantasma(lienzo, quien, x, y, tiempo, alfa)

    dibujar_reloj(lienzo, tiempo)
    dibujar_globos(lienzo, tiempo)

    # EL NUDO EN LA GARGANTA: LA GOTITA DE NERVIOS
    detalles_ramas.gotita(lienzo, X_CORALINE - 10, Y_PISO - 88)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
