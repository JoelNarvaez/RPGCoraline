"""FONDO DIBUJADO CON CODIGO: DESDE LA VENTANA, LA TIERRA SE MUEVE JUNTO A LOS ROSALES.

De noche, vista desde la ventana del cuarto de Coraline: el marco de madera
y las cortinas ocupan la pantalla y, abajo, el jardin con los rosales a la
luz de la luna. Donde Coraline enterro la llave, la tierra se mueve sola:
saltan terroncitos y, cada tanto, se asoman dedos blancos escarbando, como
si alguien tuviera muchos dedos. En el vidrio se ve el reflejo palido de
Coraline. Se usa en cap13_r06.

Lo que se mueve: los terroncitos que saltan, los dedos que escarban y se
esconden, las rosas que se mecen y la luna detras de las nubes.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, degradado, mezclar, brillo, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import partes_ramas
from interfaz.fondos import detalles_ramas

VENTANA = pygame.Rect(418, 26, 204, 260)
HOYO = (530, 244)

CAPAS = {}


def crear_jardin() -> pygame.Surface:

    """LO QUE SE VE POR LA VENTANA: CIELO DE NOCHE, LUNA, LA BARDA Y LOS ROSALES."""

    jardin = pygame.Surface((ANCHO, ALTO))
    degradado(jardin, pygame.Rect(0, 0, ANCHO, 180), (8, 10, 30), (34, 42, 80), 10)
    brillo(jardin, (580, 70), 50, (220, 226, 255), 80)
    pygame.draw.circle(jardin, (236, 236, 220), (580, 70), 12)
    for k in range(30):
        jardin.set_at((420 + (k * 61) % 200, (k * 29) % 150), (220, 220, 250))

    degradado(jardin, pygame.Rect(0, 180, ANCHO, ALTO - 180), (30, 50, 40), (14, 24, 20), 6)
    pygame.draw.rect(jardin, (50, 44, 54), (0, 176, ANCHO, 10))                          # barda
    for x in range(0, ANCHO, 12):
        pygame.draw.line(jardin, (36, 30, 40), (x, 176), (x, 186))

    # LOS ROSALES, CON ROSAS ROJAS OSCURAS
    for cx in (450, 610):
        for dx, dy, r in [(-10, 0, 14), (8, -4, 16), (0, -14, 12)]:
            pygame.draw.circle(jardin, (24, 50, 34), (cx + dx, 214 + dy), r)
        for k in range(6):
            pygame.draw.circle(jardin, (150, 30, 50), (cx - 14 + (k * 7) % 28, 202 + (k * 5) % 20), 2)

    # EL MONTONCITO DE TIERRA DONDE ENTERRO LA LLAVE
    pygame.draw.ellipse(jardin, (70, 50, 40), (HOYO[0] - 26, HOYO[1] - 8, 52, 16))
    pygame.draw.ellipse(jardin, (90, 66, 50), (HOYO[0] - 18, HOYO[1] - 10, 36, 10))
    jardin.fill((150, 160, 210), special_flags=pygame.BLEND_MULT)
    return jardin


def crear_marco() -> pygame.Surface:

    """EL CUARTO OSCURO ALREDEDOR, EL MARCO DE LA VENTANA Y LAS CORTINAS (CON EL HUECO TRANSPARENTE)."""

    marco = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    marco.fill((20, 24, 50, 255))
    for y in range(14, ALTO, 22):
        for x in range((y // 22 % 2) * 11, ANCHO, 22):
            marco.set_at((x, y), (50, 56, 96, 255))
    pygame.draw.rect(marco, (0, 0, 0, 0), VENTANA)
    pygame.draw.rect(marco, (70, 60, 70, 255), VENTANA.inflate(10, 10), 6)
    pygame.draw.line(marco, (70, 60, 70, 255), VENTANA.midtop, VENTANA.midbottom, 4)
    pygame.draw.line(marco, (70, 60, 70, 255), (VENTANA.x, VENTANA.y + 100), (VENTANA.right, VENTANA.y + 100), 4)
    pygame.draw.rect(marco, (96, 80, 70, 255), (VENTANA.x - 14, VENTANA.bottom + 4, VENTANA.width + 28, 10))
    for x, ancho in [(VENTANA.x - 24, 26), (VENTANA.right - 2, 26)]:
        pygame.draw.rect(marco, (120, 70, 90, 255), (x, VENTANA.y - 18, ancho, VENTANA.height + 30))
        for k in range(3):
            pygame.draw.line(marco, (96, 54, 72, 255), (x + 6 + k * 7, VENTANA.y - 18), (x + 6 + k * 7, VENTANA.bottom + 10))
    return marco


def dibujar_escarbar(lienzo: pygame.Surface, tiempo: float) -> None:

    """TERRONCITOS QUE SALTAN DEL MONTON Y, CADA TANTO, DEDOS QUE SE ASOMAN Y SE ESCONDEN."""

    for k in range(8):
        fase = (tiempo * 1.3 + k / 8) % 1
        x = HOYO[0] - 16 + (k * 9) % 32 + int(math.cos(k) * fase * 10)
        y = HOYO[1] - 6 - int(math.sin(fase * math.pi) * 16)
        pygame.draw.rect(lienzo, (60, 46, 40), (x, y, 2, 2))

    asoma = math.sin(tiempo * 2.2)
    if asoma > 0.2:
        for i in range(5):
            alto = int(asoma * (5 + i % 2 * 3))
            x = HOYO[0] - 12 + i * 5
            pygame.draw.rect(lienzo, mezclar(personajes.MANO_HUESO, (150, 160, 210), 0.3), (x, HOYO[1] - 6 - alto, 3, alto))
            pygame.draw.rect(lienzo, personajes.MANO_UNAS, (x, HOYO[1] - 6 - alto, 3, 1))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "jardin" not in CAPAS:
        CAPAS["jardin"] = crear_jardin()
        CAPAS["marco"] = crear_marco()
        reflejo = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        sprite = detalles_ramas.sprite_pijama(False).copy()
        sprite.set_alpha(36)
        reflejo.blit(pygame.transform.scale(sprite, (76, 184)), (VENTANA.x + 30, VENTANA.y + 40))
        CAPAS["reflejo"] = reflejo

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["jardin"].copy()
    dibujar_escarbar(lienzo, tiempo)
    lienzo.blit(CAPAS["reflejo"], (0, 0))
    lienzo.blit(CAPAS["marco"], (0, 0))
    partes_ramas.orillas(lienzo)

    mostrar(ventana, lienzo)
