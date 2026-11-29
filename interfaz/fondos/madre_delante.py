"""FONDO DIBUJADO CON CODIGO: UN ERROR. LA OTRA MADRE SE PONE DELANTE DE LA CHIMENEA.

La chimenea grande de bola_nieve.py, pero ahora la otra madre se planto
delante, justo entre Coraline y la repisa: de la bola de nieve solo se
asoma una orillita detras de su cabeza. Abre los brazos para que nadie pase. Su sonrisa se tensa (rayitas en las
comisuras y una venita). Coraline se quedo con el brazo a medio levantar,
como si fuera a senalar, y una gotita de nervios: eso fue un error. Se usa
con "espejo" en cap11_r02 (como cap11_n02), asi que no lleva letras.

Lo que se mueve: el fuego, la orillita de la bola que brilla, los botones,
la sonrisa que tiembla, la venita y la gotita.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_otro
from interfaz.fondos import bola_nieve
from interfaz.fondos import detalles_ramas

Y_PISO = salon_otro.Y_PISO
X_MADRE = 556
X_CORALINE = 452

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    salon_otro.dibujar_pared(lienzo)
    salon_otro.dibujar_piso(lienzo)
    bola_nieve.dibujar_ladrillos(lienzo)
    bola_nieve.dibujar_chimenea_grande(lienzo)
    brillo(lienzo, bola_nieve.HOGAR.center, 130, (240, 130, 70), 70)

    gris = pygame.transform.grayscale(lienzo)
    gris.set_alpha(70)
    lienzo.blit(gris, (0, 0))

    return lienzo


def crear_personajes() -> pygame.Surface:

    """LA OTRA MADRE TAPANDO LA REPISA Y CORALINE CON EL BRAZO A MEDIO LEVANTAR."""

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "brazos_abiertos")

    # EL BRAZO DE CORALINE: SE QUEDO A MEDIO CAMINO
    brazo = capa_vacia()
    hombro = (X_CORALINE + 4, Y_PISO - 50)
    mano = (X_CORALINE + 22, Y_PISO - 62)
    pygame.draw.line(brazo, personajes.CORALINE_COLORES["B"], hombro, mano, 5)
    pygame.draw.circle(brazo, personajes.CORALINE_COLORES["E"], mano, 3)

    lienzo = capa_vacia()
    pegar_con_contorno(lienzo, capa)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    pegar_con_contorno(lienzo, brazo)

    return lienzo


def dibujar_tension(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA SONRISA TENSA: RAYITAS EN LAS COMISURAS QUE TIEMBLAN Y UNA VENITA EN LA SIEN."""

    tiembla = int(math.sin(tiempo * 30) * 1)
    boca_y = 160
    for lado in (-1, 1):
        x = X_MADRE + lado * 9
        pygame.draw.line(lienzo, (120, 40, 50), (x, boca_y - 2 + tiembla), (x + lado * 3, boca_y - 5 + tiembla))

    if (tiempo % 1.8) < 1.2:
        detalles_ramas.marca_enojo(lienzo, X_MADRE - 20, 132)


def dibujar_gotita(lienzo: pygame.Surface, tiempo: float) -> None:

    fase = (tiempo % 2.2) / 2.2
    if fase < 0.7:
        detalles_ramas.gotita(lienzo, X_CORALINE - 10, Y_PISO - 88 + int(fase * 8))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()
        CAPAS["personajes"] = crear_personajes()
        orillas = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        orillas_oscuras(orillas)
        CAPAS["orillas"] = orillas

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    bola_nieve.dibujar_fuego(lienzo, tiempo)

    # LA BOLA SIGUE AHI, PERO ELLA LA TAPA: SOLO SE ASOMA UNA ORILLA DETRAS DE SU CABEZA
    detalles_ramas.luz(lienzo, bola_nieve.BOLA, bola_nieve.RADIO_BOLA + 12, (220, 240, 255),
                       30 + int((math.sin(tiempo * 2) + 1) * 20))
    salon_otro.dibujar_bola_nieve(lienzo, bola_nieve.BOLA, bola_nieve.RADIO_BOLA, tiempo)

    lienzo.blit(CAPAS["personajes"], (0, 0))
    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)
    dibujar_tension(lienzo, tiempo)
    dibujar_gotita(lienzo, tiempo)

    lienzo.blit(CAPAS["orillas"], (0, 0))
    mostrar(ventana, lienzo)
