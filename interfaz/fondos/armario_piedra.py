"""FONDO DIBUJADO CON CODIGO: LA ROPA MARAVILLOSA, VISTA POR LA PIEDRA.

Desde los ojos de Coraline, el armario del otro cuarto (cuarto_manana.py) de
cerca. Afuera de la piedra, la ropa nueva brilla con sus colores bonitos y
falsos. Por el agujero de la piedra se ve como es de verdad: gris y vieja,
como trapos que alguien uso hace mucho tiempo, con agujeros y remiendos.
La mano de Coraline (con la manga de su bata verde) sostiene la piedra.
Se usa en cap06_r06.

Aqui tambien esta componer_vista(), que usa cajita_baul.py (cap06_r08) para
ver el baul de juguetes por la piedra.

Lo que se mueve: la piedra tiembla un poquito en la mano y las estrellitas
falsas del sueter brillan afuera del agujero.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, orillas_oscuras, mostrar
from interfaz.fondos import cuarto_manana
from interfaz.fondos import piedra
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

ZONA = pygame.Rect(320, 80, ANCHO // 2, ALTO // 2)    # el pedazo del cuarto que se agranda x2
CENTRO = (528, 150)                                    # donde queda el agujero de la piedra
RADIO = 56
BORDE = 26
COLOR_VERDAD = (150, 150, 172)

CAPAS = {}


# --------------------------------------------------
# PARTES COMPARTIDAS CON cajita_baul.py
# --------------------------------------------------

def preparar_capas(cerca: pygame.Surface, clave: str) -> None:

    """GUARDA LA VISTA DE AFUERA (COLORES FALSOS EN SOMBRA) Y LA DE VERDAD (GRIS Y FRIA)."""

    verdad = pygame.transform.grayscale(cerca)
    tinte = pygame.Surface((ANCHO, ALTO))
    tinte.fill(COLOR_VERDAD)
    verdad.blit(tinte, (0, 0), special_flags=pygame.BLEND_MULT)

    afuera = cerca.copy()
    tinte.fill((190, 180, 200))
    afuera.blit(tinte, (0, 0), special_flags=pygame.BLEND_MULT)
    orillas_oscuras(afuera)

    CAPAS[clave] = (afuera, verdad)


def componer_vista(clave: str, centro: tuple, radio: int) -> pygame.Surface:

    """PEGA LA VISTA DE VERDAD DENTRO DEL AGUJERO Y LA PIEDRA ENCIMA. REGRESA EL LIENZO."""

    afuera, verdad = CAPAS[clave]
    lienzo = afuera.copy()

    vista = pygame.Surface((radio * 2, radio * 2), pygame.SRCALPHA)
    vista.blit(verdad, (radio - centro[0], radio - centro[1]))
    mascara = pygame.Surface((radio * 2, radio * 2), pygame.SRCALPHA)
    pygame.draw.circle(mascara, (255, 255, 255, 255), (radio, radio), radio)
    vista.blit(mascara, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    lienzo.blit(vista, (centro[0] - radio, centro[1] - radio))

    piedra.dibujar_piedra(lienzo, centro[0], centro[1], radio, BORDE, 0)

    return lienzo


def dibujar_mano_bata(lienzo: pygame.Surface, centro: tuple, radio: int) -> None:

    """LA MANO DE CORALINE AGARRANDO LA PIEDRA POR ABAJO, CON LA MANGA DE LA BATA VERDE."""

    x, y = centro[0] + radio // 2, centro[1] + radio + 12

    capa = capa_vacia()
    pygame.draw.polygon(capa, detalles_ramas.BATA, [(x - 10, ALTO + 10), (x - 6, y + 14), (x + 34, y + 20), (x + 50, ALTO + 10)])
    pygame.draw.line(capa, detalles_ramas.BATA_SOMBRA, (x + 20, ALTO), (x + 16, y + 22), 4)
    pygame.draw.ellipse(capa, personajes.PIEL_CHIBI, (x - 8, y - 12, 40, 32))
    for i in range(3):
        dedo = pygame.Rect(x - 14 - i * 2, y - 22 + i * 9, 20, 8)
        pygame.draw.rect(capa, personajes.PIEL_CHIBI, dedo, border_radius=3)
        pygame.draw.line(capa, personajes.PIEL_CHIBI_SOMBRA, (dedo.x + 3, dedo.bottom - 1), (dedo.right - 2, dedo.bottom - 1))
    pegar_con_contorno(lienzo, capa)


# --------------------------------------------------
# ESTA ESCENA
# --------------------------------------------------

def dibujar_trapos(verdad: pygame.Surface) -> None:

    """EN LA VISTA DE VERDAD, LA ROPA SE VUELVE TRAPOS: AGUJEROS, REMIENDOS E HILOS SUELTOS."""

    def a_cerca(x: int, y: int) -> tuple:
        return ((x - ZONA.x) * 2, (y - ZONA.y) * 2)

    for x, y in [(560, 150), (566, 176), (594, 134), (604, 148), (590, 152)]:
        cx, cy = a_cerca(x, y)
        pygame.draw.ellipse(verdad, (40, 40, 48), (cx - 4, cy - 3, 8, 6))

    for x, y in [(598, 140), (562, 164)]:
        cx, cy = a_cerca(x, y)
        pygame.draw.rect(verdad, (120, 116, 110), (cx - 6, cy - 5, 12, 10))
        pygame.draw.rect(verdad, (80, 78, 76), (cx - 6, cy - 5, 12, 10), 1)

    for x, y in [(572, 196), (612, 160), (586, 160)]:
        cx, cy = a_cerca(x, y)
        pygame.draw.line(verdad, (100, 100, 110), (cx, cy), (cx - 3, cy + 14))


def crear_cerca() -> pygame.Surface:

    """EL ARMARIO DEL OTRO CUARTO, AGRANDADO AL DOBLE."""

    cuarto = pygame.Surface((ANCHO, ALTO))
    cuarto_manana.dibujar_pared(cuarto)
    cuarto_manana.dibujar_ventana(cuarto)
    capa = capa_vacia()
    cuarto_manana.dibujar_cama(capa)
    cuarto_manana.dibujar_armario(capa)
    pegar_con_contorno(cuarto, capa)

    return pygame.transform.scale(cuarto.subsurface(ZONA), (ANCHO, ALTO))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "armario" not in CAPAS:
        preparar_capas(crear_cerca(), "armario")
        dibujar_trapos(CAPAS["armario"][1])

    tiempo = pygame.time.get_ticks() / 1000

    temblor = (int(math.sin(tiempo * 9) * 1), int(math.cos(tiempo * 7) * 1))
    centro = (CENTRO[0] + temblor[0], CENTRO[1] + temblor[1])

    lienzo = componer_vista("armario", centro, RADIO)

    # LAS ESTRELLITAS FALSAS DEL SUETER, AFUERA DEL AGUJERO
    for i, (x, y) in enumerate(cuarto_manana.ESTRELLAS_SUETER):
        px, py = (x - ZONA.x) * 2, (y - ZONA.y) * 2
        if math.hypot(px - centro[0], py - centro[1]) > RADIO + BORDE and math.sin(tiempo * 3 + i) > 0.3:
            pygame.draw.line(lienzo, (255, 250, 200), (px - 3, py), (px + 3, py))
            pygame.draw.line(lienzo, (255, 250, 200), (px, py - 3), (px, py + 3))

    dibujar_mano_bata(lienzo, centro, RADIO)

    mostrar(ventana, lienzo)
