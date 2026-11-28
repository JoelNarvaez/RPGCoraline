"""FONDO DIBUJADO CON CODIGO: CORALINE GOLPEA EL VIDRIO Y NADIE LA OYE.

El hueco de hueco_espejo.py visto de cerca (al doble). Coraline de pie,
pegada al vidrio, golpeandolo. Del otro lado, el pasillo lila
borroso y vacio. Detras de ella, el fantasma mas pequeno le susurra "NO TE
OYE". Se usa en cap07_r06.

Lo que se mueve: en cada golpe el vidrio destella y
salen ondas hacia el pasillo, que nadie escucha. El globo del susurro
aparece y se va.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = hueco_espejo.Y_PISO
VIDRIO = hueco_espejo.VIDRIO
X_CORALINE = 504
HOMBRO = (X_CORALINE + 4, Y_PISO - 58)
FANTASMA = (444, 204)                  # el pequeno, detras de ella
ACERCAMIENTO = (260, 135)

CICLO_GOLPE = 0.6                      # cada cuanto pega

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    hueco_espejo.dibujar_hueco(lienzo, 1)
    hueco_espejo.luz_del_vidrio(lienzo)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    return lienzo


def avance_golpe(tiempo: float) -> float:

    """0 = EL PUNO ATRAS, 1 = PEGADO AL VIDRIO. VA RAPIDO Y REGRESA DESPACIO."""

    fase = (tiempo % CICLO_GOLPE) / CICLO_GOLPE

    if fase < 0.25:
        return fase / 0.25

    return 1 - (fase - 0.25) / 0.75


def dibujar_impacto(lienzo: pygame.Surface, tiempo: float) -> None:

    """CUANDO EL PUNO TOCA EL VIDRIO: DESTELLO, TEMBLOR DEL VIDRIO Y ONDAS QUE SE PIERDEN EN EL PASILLO."""

    fase = (tiempo % CICLO_GOLPE) / CICLO_GOLPE
    y = HOMBRO[1] - 14

    if 0.2 < fase < 0.45:
        x = VIDRIO.x + 3
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (1, 1), (-1, -1)]:
            pygame.draw.line(lienzo, (220, 236, 255), (x + dx * 2, y + dy * 2), (x + dx * 5, y + dy * 5))
        pygame.draw.line(lienzo, (190, 210, 240), (VIDRIO.x + 1, VIDRIO.y), (VIDRIO.x + 1, VIDRIO.bottom - 1))

    detalles_ramas.ondas(lienzo, (VIDRIO.right, y), tiempo * 2, (150, 160, 200), True, 2, 0.7)


def dibujar_susurro(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL FANTASMA PEQUENO, CASI INVISIBLE, Y SU GLOBO: APARECE LA SEGUNDA MITAD DE CADA 5 SEGUNDOS."""

    fase = tiempo % 5
    alfa = 60 + int(max(0.0, math.sin(fase / 5 * math.pi)) * 60)

    hueco_espejo.dibujar_fantasma(lienzo, "pequeno", FANTASMA[0], FANTASMA[1], tiempo, alfa)

    if fase > 2.5:
        boca = (FANTASMA[0] + 4, FANTASMA[1] + 46)
        partes_ramas.globo_con_letras(lienzo, (474, 176), "NO TE OYE", boca)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_susurro(lienzo, tiempo)
    dibujar_impacto(lienzo, tiempo)
    detalles_ramas.gotita(lienzo, X_CORALINE - 10, Y_PISO - 86)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
