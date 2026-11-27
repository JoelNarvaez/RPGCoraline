"""FONDO DIBUJADO CON CODIGO: NO HAY GATOS EN EL TEATRO, SOLO PERROS QUE LA MIRAN.

El teatro casi a oscuras. Todos los perros del publico voltearon hacia el
fondo de la sala, donde Coraline abre la puerta de atras (un rectangulo de
luz). Solo se les ven los ojos amarillos. En una butaca vacia hay la silueta
punteada de un gato con un signo de pregunta: el gato no esta. Se usa en
cap04_r16.

Lo que se mueve: los ojos de los perros parpadean a destiempo, la luz de la
puerta tiembla y la silueta del gato aparece y se borra.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, brillo, mostrar
from interfaz.fondos import teatro_vecinas
from interfaz.fondos import teatro_ramas
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

PUERTA = pygame.Rect(586, 230, 46, 130)
X_CORALINE = 606
GATO_AUSENTE = (452, 300)            # centro de los pies de la silueta punteada

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = teatro_vecinas.crear_fijo().copy()
    personajes.dibujar_spink_joven(lienzo, 450, teatro_ramas.Y_ESCENARIO)
    personajes.dibujar_forcible_joven(lienzo, 560, teatro_ramas.Y_ESCENARIO)

    # LOS PERROS SE DIBUJAN VOLTEADOS: MIRAN AL FONDO DE LA SALA (A LA DERECHA)
    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    teatro_ramas.dibujar_perros(capa, 0, False)
    lienzo.blit(pygame.transform.flip(capa, True, False), (0, 0))

    teatro_ramas.ambiente(lienzo, (4, 2, 10, 200))

    # LA PUERTA DE ATRAS, ABIERTA, CON LUZ DEL PASILLO
    pygame.draw.rect(lienzo, (30, 20, 26), PUERTA.inflate(6, 0))
    pygame.draw.rect(lienzo, (220, 200, 170), PUERTA.inflate(-8, -4))
    brillo(lienzo, PUERTA.center, 90, (255, 220, 170), 60)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, PUERTA.bottom - 4, True)

    return lienzo


def dibujar_gato_ausente(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA SILUETA PUNTEADA DEL GATO EN UNA BUTACA, CON "?" (APARECE Y SE BORRA)."""

    fuerza = (math.sin(tiempo * 1.2) + 1) / 2

    if fuerza < 0.25:
        return

    silueta = personajes.sprite_gato(True)

    if "gato" not in CAPAS:
        CAPAS["gato"] = detalles_ramas.silueta_punteada(silueta, (200, 200, 220))

    capa = CAPAS["gato"].copy()

    capa.set_alpha(int(220 * fuerza))
    x, y = GATO_AUSENTE
    lienzo.blit(capa, (x - silueta.get_width() // 2, y - silueta.get_height()))

    detalles_ramas.letras(lienzo, "?", x + 20, y - 86, (220, 220, 240), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    teatro_ramas.dibujar_ojos_perros(lienzo, tiempo, (250, 220, 90), True)
    dibujar_gato_ausente(lienzo, tiempo)

    capa = pygame.Surface((PUERTA.width, 4), pygame.SRCALPHA)
    capa.fill((255, 230, 190, 80 + int(math.sin(tiempo * 5) * 40)))
    lienzo.blit(capa, (PUERTA.x, PUERTA.bottom - 4))

    mostrar(ventana, lienzo)
