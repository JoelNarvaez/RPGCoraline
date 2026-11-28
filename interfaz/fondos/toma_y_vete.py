"""FONDO DIBUJADO CON CODIGO: "TOMA LO QUE VINISTE A BUSCAR Y VETE".

El teatro abandonado (teatro_partes.py). Coraline les pidio ayuda; las dos
voces se rien, tristes, y la criatura se da la vuelta para no ver: sus dos
cabezas quedan de espaldas (sin cara). Mientras, la canica pegada en la
telarana brilla mas fuerte, como llamando a Coraline. Se usa en cap08_r16.

Lo que se mueve: risitas tristes que suben ("JE") y se borran, la criatura
que respira de espaldas, la canica que late con un destello y los ojos de
los perros.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import teatro_abandonado
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import teatro_partes

X_CORALINE = teatro_abandonado.X_CORALINE
Y_CORALINE = teatro_abandonado.Y_CORALINE
X_CRIATURA = teatro_partes.X_CRIATURA
Y_ESCENARIO = teatro_partes.Y_ESCENARIO
CANICA = teatro_abandonado.CANICA

CAPAS = {}


def crear_criatura_de_espaldas() -> pygame.Surface:

    """LA CRIATURA DE teatro_abandonado.py CON LAS CABEZAS DE ESPALDAS: SOLO PELO, SIN CARA,
    Y LOS BRAZOS ABRAZANDOSE (NO QUIERE VER)."""

    capa = capa_vacia()
    x, y = X_CRIATURA, Y_ESCENARIO
    palido = teatro_partes.COLOR_PALIDO
    sombra = teatro_partes.COLOR_PALIDO_SOMBRA

    for dx in [-24, -12, 6, 20]:
        pygame.draw.rect(capa, sombra, (x + dx, y - 12, 5, 12))
    pygame.draw.ellipse(capa, palido, (x - 34, y - 62, 68, 54))
    pygame.draw.ellipse(capa, sombra, (x - 30, y - 56, 32, 46))
    pygame.draw.line(capa, sombra, (x + 2, y - 58), (x + 6, y - 12))

    # LOS BRAZOS CRUZADOS SOBRE EL CUERPO
    pygame.draw.line(capa, sombra, (x - 30, y - 40), (x + 26, y - 30), 3)
    pygame.draw.line(capa, sombra, (x + 30, y - 44), (x - 24, y - 24), 3)

    # LAS NUCAS: LA DEL CHONGO Y LA DE LOS RIZOS (EL PELO TAPA TODA LA CABEZA)
    pygame.draw.circle(capa, sombra, (x - 14, y - 70), 10)
    pygame.draw.circle(capa, palido, (x - 14, y - 76), 6)
    pygame.draw.circle(capa, sombra, (x + 14, y - 74), 10)
    for rx, ry in [(-7, -4), (-2, -8), (4, -7), (8, -2), (0, 0), (-5, 3), (5, 3)]:
        pygame.draw.circle(capa, palido, (x + 14 + rx, y - 74 + ry), 3)

    criatura = capa_vacia()
    pegar_con_contorno(criatura, capa)

    return criatura


def crear_fijo() -> pygame.Surface:

    lienzo = teatro_partes.crear_base()
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_CORALINE, True)

    return lienzo


def dibujar_risitas(lienzo: pygame.Surface, tiempo: float) -> None:

    for i in range(2):
        fase = (tiempo * 0.4 + i * 0.5) % 1
        x = X_CRIATURA - 20 + i * 34 + int(math.sin(fase * 6) * 3)
        y = Y_ESCENARIO - 96 - int(fase * 30)
        capa = pygame.Surface((24, 12), pygame.SRCALPHA)
        detalles_ramas.letras(capa, "JE", 1, 1, (200, 200, 214, 255), 2)
        capa.set_alpha(int(220 * (1 - fase)))
        lienzo.blit(capa, (x, y))


def dibujar_canica_llamando(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA CANICA LATE CON LUZ, COMO DICIENDO "AQUI ESTOY"."""

    latido = (math.sin(tiempo * 3) + 1) / 2
    detalles_ramas.luz(lienzo, CANICA, 22, (255, 230, 240), int(20 + latido * 50))
    teatro_abandonado.dibujar_canica_pegada(lienzo, tiempo)

    if latido > 0.8:
        detalles_ramas.ondas(lienzo, CANICA, tiempo, (255, 220, 236), False, 2, 1.2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()
        CAPAS["criatura"] = crear_criatura_de_espaldas()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    respira = 1 if math.sin(tiempo * 1.2) > 0 else 0
    lienzo.blit(CAPAS["criatura"], (0, -respira))

    dibujar_risitas(lienzo, tiempo)
    dibujar_canica_llamando(lienzo, tiempo)
    teatro_abandonado.dibujar_brillo_telarana(lienzo, tiempo)
    teatro_abandonado.dibujar_ojos_perros(lienzo, tiempo, (220, 220, 160))

    if tiempo % 4 < 2.5:
        partes_ramas.lagrimas(lienzo, X_CORALINE + 8, Y_CORALINE - 68, tiempo)

    mostrar(ventana, lienzo)
