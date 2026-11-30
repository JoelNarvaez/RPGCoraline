"""FONDO DEL FINAL AGRIDULCE: LA LUZ PRENDIDA."""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar, brillo
from interfaz.fondos import casa_ramas
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import fin_partes

LAMPARA = (421, 238)
X_CORALINE = 496
Y_PISO = 300
SOMBRA = pygame.Rect(540, 96, 58, 140)
BOTONES_PISO = [(452, 304), (560, 310), (590, 302)]

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = casa_ramas.cuarto_noche(True).copy()
    # LA LAMPARITA DEL BURO
    pygame.draw.polygon(lienzo, (230, 200, 150), [(LAMPARA[0] - 7, LAMPARA[1] + 8), (LAMPARA[0] + 7, LAMPARA[1] + 8),
                                                  (LAMPARA[0] + 4, LAMPARA[1]), (LAMPARA[0] - 4, LAMPARA[1])])
    pygame.draw.line(lienzo, (90, 70, 60), (LAMPARA[0], LAMPARA[1] + 8), (LAMPARA[0], LAMPARA[1] + 12), 2)
    for x, y in BOTONES_PISO:
        pygame.draw.circle(lienzo, (30, 26, 34), (x, y), 3)
        lienzo.set_at((x - 1, y - 1), (110, 104, 120))
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    return lienzo


def intensidad_lampara(tiempo: float) -> float:

    """1 = PRENDIDA. CADA 5 SEGUNDOS PARPADEA Y SE APAGA UN MOMENTO."""

    fase = tiempo % 5
    if 3.4 < fase < 4.4:
        return 0.15 + 0.15 * abs(math.sin(fase * 40))
    return 0.9 + 0.1 * math.sin(tiempo * 9)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()
        prendida = CAPAS["fijo"].copy()
        brillo(prendida, LAMPARA, 110, (255, 200, 130), 70)
        CAPAS["prendida"] = prendida

    tiempo = pygame.time.get_ticks() / 1000
    luz = intensidad_lampara(tiempo)
    if luz > 0.5:
        lienzo = CAPAS["prendida"].copy()
    else:
        lienzo = CAPAS["fijo"].copy()

    # CUANDO LA LUZ BAJA, LA SOMBRA DE LA PARED APARECE CON SUS OJOS DE BOTON
    oscuridad = 1 - luz
    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.ellipse(capa, (6, 4, 12, int(200 * oscuridad)), SOMBRA)
    pygame.draw.ellipse(capa, (6, 4, 12, int(200 * oscuridad)), (SOMBRA.x + 10, SOMBRA.y - 24, 38, 40))
    lienzo.blit(capa, (0, 0))
    fin_partes.velo(lienzo, (4, 4, 16, int(140 * oscuridad)))
    if oscuridad > 0.5:
        personajes.dibujar_botones(lienzo, [(SOMBRA.x + 22, SOMBRA.y - 6), (SOMBRA.x + 36, SOMBRA.y - 6)], tiempo)
        detalles_ramas.marca_sorpresa(lienzo, X_CORALINE + 6, Y_PISO - 106)

    mostrar(ventana, lienzo)
