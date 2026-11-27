"""FONDO DIBUJADO CON CODIGO: "AQUI TODO VUELVE A DONDE DEBE ESTAR. TU TAMBIEN".

La cocina de cocina_propuesta.py se pone roja y oscura. La otra madre sigue
detras de la mesa, sin moverse, pero su sombra crece enorme en la pared, con
los dedos largos. En su globo dice TU TAMBIEN. Coraline no espera a oir mas:
corre hacia la izquierda, hacia el pasillo. Se usa en cap04_r23.

Lo que se mueve: Coraline corriendo, la sombra que respira en la pared, la
flama de la vela y los botones de la otra madre.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, orillas_oscuras, mostrar
from interfaz.fondos import cocina_propuesta
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = cocina_propuesta.Y_PISO
X_MADRE = cocina_propuesta.X_MADRE
X_CORALINE = 440

CAPAS = {}


def crear_sombra() -> pygame.Surface:

    """LA SILUETA DE LA OTRA MADRE AL TRIPLE, COMO SOMBRA OSCURA Y TRANSPARENTE."""

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, 320, "brazos_abiertos")
    silueta = pygame.mask.from_surface(capa, 60).to_surface(setcolor=(30, 6, 16, 140), unsetcolor=(0, 0, 0, 0))
    pedazo = silueta.subsurface(pygame.Rect(250, 110, 140, 200)).copy()

    return pygame.transform.scale(pedazo, (280, 400))


def crear_fondo() -> pygame.Surface:

    """LA PARED Y LOS MUEBLES, YA ROJIZOS Y OSCUROS (LA SOMBRA SE PEGA ENCIMA DE ESTO)."""

    lienzo = pygame.Surface((ANCHO, ALTO))

    cocina_propuesta.dibujar_pared(lienzo)
    cocina_propuesta.dibujar_piso(lienzo)
    cocina_propuesta.dibujar_ventana(lienzo)
    cocina_propuesta.dibujar_alacenas(lienzo)
    cocina_propuesta.dibujar_ollas(lienzo)

    detalles_ramas.oscurecer(lienzo, (70, 10, 30, 110))

    return lienzo


def crear_frente() -> pygame.Surface:

    """LA OTRA MADRE, LA MESA Y LA CAJITA EN UNA CAPA TRANSPARENTE (VAN DELANTE DE LA SOMBRA)."""

    frente = capa_vacia()

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "normal")
    pegar_con_contorno(frente, capa)

    cocina_propuesta.dibujar_mesa(frente)
    cocina_propuesta.dibujar_cajita_botones(frente)

    return frente


def dibujar_globo(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA OTRA MADRE DICE "TU TAMBIEN" (4 DE CADA 6 SEGUNDOS)."""

    if tiempo % 6 > 4:
        return

    texto = "TÚ TAMBIÉN"
    ancho = detalles_ramas.ancho_letras(texto) + 14
    rect = pygame.Rect(X_MADRE - ancho - 10, 96, ancho, 16)

    detalles_ramas.burbuja(lienzo, rect, (X_MADRE - 8, 136))
    detalles_ramas.letras(lienzo, texto, rect.x + 7, rect.y + 6, (150, 20, 40))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fondo" not in CAPAS:
        CAPAS["fondo"] = crear_fondo()
        CAPAS["frente"] = crear_frente()
        CAPAS["sombra"] = crear_sombra()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fondo"].copy()

    # LA SOMBRA ENORME EN LA PARED, DETRAS DE LA OTRA MADRE; CRECE Y SE ENCOGE COMO SI RESPIRARA
    respiro = int(math.sin(tiempo * 1.5) * 6)
    lienzo.blit(CAPAS["sombra"], (X_MADRE - 150 - respiro, -40 - respiro))
    lienzo.blit(CAPAS["frente"], (0, 0))

    detalles_ramas.luz(lienzo, (X_MADRE, 150), 70, (255, 90, 110), 30)
    orillas_oscuras(lienzo)

    cocina_propuesta.dibujar_flama(lienzo, tiempo)
    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)

    detalles_ramas.coraline_corre(lienzo, X_CORALINE, Y_PISO, False, tiempo)
    dibujar_globo(lienzo, tiempo)

    mostrar(ventana, lienzo)
