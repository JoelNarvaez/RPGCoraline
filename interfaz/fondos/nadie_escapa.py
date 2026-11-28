"""FONDO DIBUJADO CON CODIGO: NADIE HA ESCAPADO NUNCA.

El hueco de hueco_espejo.py visto de cerca (al doble). Coraline pregunto
como escapar ella sola. En su nube de pensamiento aparece una puerta... que
se tacha con una X. La nina de la cofia le dice, sin enojo, "TODOS
PREGUNTAMOS LO MISMO", y a Coraline se le suben los colores de verguenza.
Se usa en cap07_r03.

Lo que se mueve: la nube con la puerta (la X se dibuja de golpe), luego el
globo de la nina (ciclo de 7 s); los cachetes rojos de Coraline laten.
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = hueco_espejo.Y_PISO
X_CORALINE = 504
CACHETE = (X_CORALINE + 6, Y_PISO - 66)
FANTASMAS = [("cofia", 552, 192), ("capa", 582, 184), ("pequeno", 466, 216)]
NUBE = pygame.Rect(496, 136, 52, 40)
ACERCAMIENTO = (280, 135)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    hueco_espejo.dibujar_hueco(lienzo, 0.4)

    for quien, x, y in FANTASMAS:
        detalles_ramas.luz(lienzo, (x, y + 34), 40, (190, 206, 246), 30)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    return lienzo


def dibujar_puerta_tachada(lienzo: pygame.Surface, tachada: bool) -> None:

    """LA NUBE DE CORALINE CON UNA PUERTA ABIERTA HACIA LA LUZ; SI tachada, UNA X ROJA ENCIMA."""

    detalles_ramas.nube(lienzo, NUBE, (X_CORALINE + 2, Y_PISO - 92))

    x, y = NUBE.centerx, NUBE.centery
    capa = capa_vacia()
    pygame.draw.rect(capa, (250, 236, 180), (x - 7, y - 11, 14, 20))
    pygame.draw.polygon(capa, (150, 96, 70), [(x - 7, y - 11), (x - 1, y - 9), (x - 1, y + 11), (x - 7, y + 9)])
    pygame.draw.rect(capa, (230, 200, 90), (x - 3, y, 1, 2))
    pegar_con_contorno(lienzo, capa)

    if tachada:
        rojo = detalles_ramas.COLOR_ENOJO
        pygame.draw.line(lienzo, rojo, (x - 11, y - 13), (x + 11, y + 11), 3)
        pygame.draw.line(lienzo, rojo, (x + 11, y - 13), (x - 11, y + 11), 3)


def dibujar_verguenza(lienzo: pygame.Surface, tiempo: float) -> None:

    """CACHETES ROJOS QUE LATEN Y TRES RAYITAS DE VERGUENZA ABAJO DEL OJO."""

    fuerza = 120 + int(abs(((tiempo * 1.5) % 2) - 1) * 100)
    capa = pygame.Surface((12, 6), pygame.SRCALPHA)
    pygame.draw.ellipse(capa, (230, 90, 100, fuerza), capa.get_rect())
    lienzo.blit(capa, (CACHETE[0] - 6, CACHETE[1] - 3))

    for i in range(3):
        pygame.draw.line(lienzo, (200, 70, 80), (CACHETE[0] - 3 + i * 3, CACHETE[1] - 1), (CACHETE[0] - 4 + i * 3, CACHETE[1] + 1))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 7

    lienzo = CAPAS["fijo"].copy()

    for quien, x, y in FANTASMAS:
        hueco_espejo.dibujar_fantasma(lienzo, quien, x, y, tiempo, 150)

    if fase < 3.5:
        dibujar_puerta_tachada(lienzo, fase > 1.4)
    else:
        boca = (FANTASMAS[0][1] - 2, FANTASMAS[0][2] + 22)
        partes_ramas.globo_con_letras(lienzo, (540, 162), "TODOS PREGUNTAMOS LO MISMO", boca)

    dibujar_verguenza(lienzo, tiempo)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
