"""FONDO DEL FINAL BUENO: SIN PESADILLAS."""

import math

import pygame

from interfaz.fondos.pintura import mostrar, mezclar, capa_vacia, pegar_con_contorno
from interfaz.fondos import casa_ramas
from interfaz.fondos import personajes
from interfaz.fondos import partes_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import fin_partes

ALMOHADA = (602, 250)
SUENO = pygame.Rect(452, 82, 132, 82)

CAPAS = {}


def dibujar_dormida(lienzo: pygame.Surface) -> None:

    """EL PELO AZUL DE CORALINE EN LA ALMOHADA Y SU BULTO BAJO LA COLCHA."""

    capa = capa_vacia()
    pygame.draw.ellipse(capa, (196, 186, 214), (560, 254, 70, 16))
    pygame.draw.circle(capa, personajes.PELO, ALMOHADA, 8)
    pygame.draw.circle(capa, personajes.PELO_BRILLO, (ALMOHADA[0] - 3, ALMOHADA[1] - 3), 2)
    capa.set_at((ALMOHADA[0] + 5, ALMOHADA[1] - 4), personajes.PASADOR)
    pegar_con_contorno(lienzo, capa)


def crear_fijo() -> pygame.Surface:

    lienzo = casa_ramas.cuarto_noche(False).copy()
    # AMANECE: UN VELO TIBIO
    fin_partes.velo(lienzo, (255, 190, 140, 30))
    dibujar_dormida(lienzo)
    return lienzo


def dibujar_sueno(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA NUBE DEL SUENO CON EL PRADO Y LOS TRES NINOS QUE FLOTAN DESPIDIENDOSE."""

    detalles_ramas.nube(lienzo, SUENO, (ALMOHADA[0] - 6, ALMOHADA[1] - 14), (250, 246, 236))
    adentro = SUENO.inflate(-30, -30)
    pygame.draw.ellipse(lienzo, (150, 210, 140), (adentro.x, adentro.centery, adentro.width, adentro.height // 2 + 4))
    pygame.draw.circle(lienzo, (255, 236, 160), (adentro.right - 8, adentro.y + 6), 5)
    for k, color in enumerate([(110, 130, 210), (230, 150, 170), (240, 210, 110)]):
        x = adentro.x + 16 + k * 22
        y = adentro.centery - 4 + int(math.sin(tiempo * 2 + k) * 3)
        pygame.draw.circle(lienzo, mezclar(color, (255, 255, 255), 0.4), (x, y - 6), 4)
        pygame.draw.polygon(lienzo, color, [(x - 4, y + 6), (x + 4, y + 6), (x, y - 3)])


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    fin_partes.cono_de_luz(lienzo, (445, 120), (470, 300), 120, (255, 210, 150), 34 + int(math.sin(tiempo) * 8))
    fin_partes.motas(lienzo, tiempo, pygame.Rect(410, 130, 120, 170), (255, 230, 180), 14, 5)
    personajes.dibujar_gato(lienzo, 540, 260, True, tiempo)
    partes_ramas.zetas(lienzo, ALMOHADA[0] + 8, ALMOHADA[1] - 14, tiempo, False)
    partes_ramas.zetas(lienzo, 530, 220, tiempo + 1.3, True)
    dibujar_sueno(lienzo, tiempo)
    mostrar(ventana, lienzo)
