"""FONDO DIBUJADO CON CODIGO: "ALLA, DEL OTRO LADO. AQUI ESTOY YO. YO SOY LA OTRA".

La cocina del otro mundo (otra_cocina.py). Coraline pregunto por su mama de
verdad. La otra madre contesta sin dejar de sonreir: en su globo, una puerta
pequena con, del otro lado y muy lejos, la casa de Coraline con dos
figuritas chiquitas (sus papas). Luego el globo cambia: un dedo que se
señala a si misma, con dos botones (yo soy la otra). Se usa en cap03_r23.

Lo que se mueve (ciclo de 7 s): los dos globos, el vapor del pollo, la vela
y los botones.
"""

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import otra_cocina
from interfaz.fondos import sala_actrices
from interfaz.fondos import cocina_ramas

X_MADRE = otra_cocina.X_MADRE
BOCA = (X_MADRE, 158)
GLOBO = (526, 100)

CAPAS = {}


def dibujar_lejos(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.rect(capa, (120, 90, 70), (x - 8, y - 10, 16, 20))
    pegar_con_contorno(lienzo, capa)
    pygame.draw.rect(lienzo, (190, 210, 230), (x - 6, y - 8, 12, 16))
    pygame.draw.rect(lienzo, (226, 150, 170), (x - 3, y, 6, 5))
    pygame.draw.polygon(lienzo, (110, 60, 80), [(x - 4, y), (x, y - 3), (x + 4, y)])
    lienzo.set_at((x - 4, y + 6), (40, 40, 60))
    lienzo.set_at((x + 4, y + 6), (40, 40, 60))


def dibujar_yo(lienzo: pygame.Surface, x: int, y: int) -> None:

    pygame.draw.circle(lienzo, (240, 230, 220), (x, y), 7)
    for dx in (-3, 3):
        pygame.draw.circle(lienzo, (20, 16, 20), (x + dx, y - 1), 2)
    pygame.draw.line(lienzo, (236, 226, 214), (x + 12, y + 8), (x + 8, y + 3), 2)
    lienzo.set_at((x + 8, y + 2), (200, 30, 40))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = otra_cocina.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    pollo = personajes.charola_otra_madre(X_MADRE)
    sala_actrices.dibujar_vapor(lienzo, pollo[0], pollo[1] - 8, tiempo)
    otra_cocina.dibujar_flama(lienzo, tiempo)
    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)

    if tiempo % 7 < 3.5:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 24, 24, dibujar_lejos, BOCA)
    else:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 24, 22, dibujar_yo, BOCA)

    mostrar(ventana, lienzo)
