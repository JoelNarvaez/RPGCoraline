"""FONDO DIBUJADO CON CODIGO: DONDE EL PASTO SE VUELVE LUZ. "YA NO DA MIEDO".

El prado del sueno visto de otra manera: ya sin mantel, el pasto alto sigue
hasta el horizonte y alla al final se vuelve pura luz blanca y dorada. Los
tres ninos estan parados mirando hacia alla, de espaldas, muy tranquilos;
Coraline los mira a ellos desde atras. Rayos de luz suben del final del
prado y pasan petalos. Se usa en cap12_r12.

Lo que se mueve: la luz del final que respira, los rayos que giran
despacio, el pasto que se mece, los ninos que flotan y los petalos.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, degradado, brillo, mezclar, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import picnic_prado
from interfaz.fondos import jardin_pozo
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas

Y_PISO = 300
LUZ = (640, 200)
X_CORALINE = 430

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    degradado(lienzo, pygame.Rect(0, 0, ANCHO, 210), (160, 200, 236), (255, 236, 210), 12)

    # LOMAS QUE SE VAN HACIA LA LUZ
    pygame.draw.ellipse(lienzo, (160, 196, 150), (100, 180, 700, 80))
    degradado(lienzo, pygame.Rect(0, 206, ANCHO, ALTO - 206), (130, 186, 110), (80, 140, 76), 8)
    for x in range(0, ANCHO, 3):
        alto = 4 + (x * 7) % 9
        pygame.draw.line(lienzo, (96, 156, 86), (x, 210), (x, 210 - alto))

    # EL FINAL DEL PRADO: LUZ BLANCA Y DORADA
    brillo(lienzo, LUZ, 260, (255, 250, 230), 255)
    brillo(lienzo, LUZ, 140, (255, 255, 255), 255)

    # FLORES
    for k in range(80):
        x = (k * 97) % ANCHO
        y = 224 + (k * 37) % (ALTO - 230)
        lienzo.set_at((x, y), [(250, 250, 240), (250, 200, 80), (236, 120, 150)][k % 3])

    return lienzo


def dibujar_rayos(lienzo: pygame.Surface, tiempo: float) -> None:

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    for k in range(7):
        angulo = math.pi + (k - 3) * 0.22 + math.sin(tiempo * 0.3 + k) * 0.05
        fin = (LUZ[0] + int(math.cos(angulo) * 520), LUZ[1] + int(math.sin(angulo) * 520))
        pygame.draw.polygon(capa, (255, 250, 220, 26), [LUZ, fin, (fin[0], fin[1] + 30)])
    lienzo.blit(capa, (0, 0))


def nino_de_espaldas(quien: str) -> pygame.Surface:

    """EL NINO DE COLOR, PERO DE ESPALDAS: SE LE TAPA LA CARA CON SU PELO O SU COFIA."""

    clave = "espalda_" + quien
    if clave not in CAPAS:
        color = {n[0]: n[3] for n in picnic_prado.NINOS}[quien]
        sprite = picnic_prado.sprite_nino(quien, color).copy()
        cara = (20, 40) if quien == "pequeno" else (20, 15)
        pelo = {"capa": (246, 240, 226), "cofia": (250, 246, 236), "pequeno": (200, 160, 110)}[quien]
        pygame.draw.circle(sprite, pelo, cara, 7)
        CAPAS[clave] = sprite
    return CAPAS[clave]


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    respira = int((math.sin(tiempo * 1.2) + 1) * 20)
    detalles_ramas.luz(lienzo, LUZ, 120 + respira, (255, 255, 240), 120)
    dibujar_rayos(lienzo, tiempo)

    for i, (quien, x, y) in enumerate([("capa", 506, Y_PISO - 94), ("cofia", 540, Y_PISO - 92), ("pequeno", 572, Y_PISO - 104)]):
        sprite = nino_de_espaldas(quien)
        flota = int(math.sin(tiempo * 1.4 + i * 2) * 3)
        lienzo.blit(sprite, (x - sprite.get_width() // 2, y + flota))

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 4, True)
    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 400, ANCHO, Y_PISO + 20, (90, 150, 80))
    picnic_prado.dibujar_petalos(lienzo, tiempo)

    mostrar(ventana, lienzo)
