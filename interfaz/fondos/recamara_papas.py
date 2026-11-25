"""FONDO DIBUJADO CON CODIGO: LA RECAMARA DE LOS PAPAS A MEDIANOCHE.

Coraline, en pijama (la de pasillo_noche.py), va a despertar a sus papas.
La cama grande esta de lado: la mama duerme de espaldas, hecha bolita bajo
la cobija, y el papa abre un solo ojo y murmura algo antes de volver a
dormirse. Entra luz de luna por la ventana. Se usa en cap01_r25.

Lo que se mueve: el ojo del papa (se abre, se entrecierra y se cierra), las
"z" de la mama, el murmullo del papa y la respiracion de la cobija.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mezclar, degradado, brillo, orillas_oscuras, mostrar
from interfaz.fondos import pasillo_noche
from interfaz.fondos import personajes

Y_PISO = 300
CAMA = pygame.Rect(470, 246, 160, 30)        # el colchon con la cobija
CABECERA = pygame.Rect(616, 200, 18, Y_PISO - 200)
VENTANA = pygame.Rect(500, 56, 48, 68)
CABEZA_PAPA = (594, 238)
CABEZA_MAMA = (566, 236)
X_CORALINE = 438

COLOR_COBIJA = (70, 66, 120)

CAPAS = {}


def dibujar_cuarto(lienzo: pygame.Surface) -> None:

    """PARED AZUL OSCURO CON RAYAS, ZOCLO, PISO Y LA VENTANA CON LA LUNA."""

    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_PISO), (10, 12, 26), (34, 38, 66), 24)

    for x in range(0, ANCHO, 20):
        pygame.draw.line(lienzo, (26, 30, 54), (x, 20), (x, Y_PISO))

    pygame.draw.rect(lienzo, (16, 18, 34), (0, Y_PISO - 8, ANCHO, 8))
    degradado(lienzo, pygame.Rect(0, Y_PISO, ANCHO, ALTO - Y_PISO), (30, 24, 34), (12, 10, 16), 4)

    for y in [Y_PISO + 8, Y_PISO + 18, Y_PISO + 32]:
        pygame.draw.line(lienzo, (18, 14, 22), (0, y), (ANCHO, y))

    pygame.draw.rect(lienzo, (60, 64, 90), VENTANA.inflate(8, 8))
    degradado(lienzo, VENTANA, (16, 22, 52), (40, 52, 96), 6)
    pygame.draw.circle(lienzo, (226, 230, 240), (VENTANA.x + 14, VENTANA.y + 16), 7)
    pygame.draw.line(lienzo, (60, 64, 90), VENTANA.midtop, VENTANA.midbottom, 2)
    pygame.draw.line(lienzo, (60, 64, 90), VENTANA.midleft, VENTANA.midright, 2)

    # LUZ DE LUNA SOBRE LA CAMA
    luz = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(luz, (150, 170, 230, 24), [(VENTANA.x, VENTANA.bottom), (VENTANA.right, VENTANA.bottom),
                                                    (VENTANA.right + 30, CAMA.bottom), (VENTANA.x - 20, CAMA.bottom)])
    lienzo.blit(luz, (0, 0))


def dibujar_cama(lienzo: pygame.Surface) -> None:

    """CABECERA DE MADERA, PATAS Y BASE DE LA CAMA."""

    capa = capa_vacia()

    pygame.draw.rect(capa, (70, 44, 36), CABECERA, border_top_left_radius=8, border_top_right_radius=8)
    pygame.draw.rect(capa, (56, 34, 28), (CAMA.x - 4, CAMA.y + 4, 8, Y_PISO - CAMA.y - 4))
    pygame.draw.rect(capa, (56, 34, 28), (CAMA.x, CAMA.bottom, CAMA.width, 8))

    pegar_con_contorno(lienzo, capa)


def crear_cabezas() -> pygame.Surface:

    """ALMOHADAS Y LAS DOS CABEZAS EN UNA CAPA QUE VA ENCIMA DE LA COBIJA (LOS OJOS VAN APARTE)."""

    capa = capa_vacia()

    # ALMOHADAS
    pygame.draw.ellipse(capa, (200, 204, 220), (CABEZA_MAMA[0] - 14, CAMA.y - 6, 28, 12))
    pygame.draw.ellipse(capa, (200, 204, 220), (CABEZA_PAPA[0] - 12, CAMA.y - 8, 28, 12))

    # LA MAMA DE ESPALDAS: SOLO SE VE SU PELO NEGRO
    pygame.draw.circle(capa, (28, 24, 32), CABEZA_MAMA, 9)
    pygame.draw.circle(capa, (60, 54, 70), (CABEZA_MAMA[0] - 3, CABEZA_MAMA[1] - 4), 2)

    # EL PAPA BOCA ARRIBA, VOLTEANDO HACIA CORALINE (LOS OJOS VAN APARTE)
    x, y = CABEZA_PAPA
    pygame.draw.circle(capa, personajes.PADRE_PIEL, (x, y), 9)
    pygame.draw.ellipse(capa, personajes.PADRE_PELO, (x - 4, y - 11, 16, 10))
    pygame.draw.circle(capa, personajes.PADRE_PIEL_SOMBRA, (x - 8, y + 1), 2)       # nariz
    pygame.draw.line(capa, COLOR_CONTORNO, (x - 5, y + 5), (x - 2, y + 5))           # boca

    cabezas = capa_vacia()
    pegar_con_contorno(cabezas, capa)

    return cabezas


def dibujar_coraline(lienzo: pygame.Surface) -> None:

    """CORALINE EN PIJAMA JUNTO A LA CAMA, MIRANDO A SUS PAPAS."""

    sprite = pasillo_noche.sprite_pijama()

    sombra = pygame.Surface((sprite.get_width() + 6, 6), pygame.SRCALPHA)
    pygame.draw.ellipse(sombra, (0, 0, 0, 120), sombra.get_rect())
    lienzo.blit(sombra, (X_CORALINE - sombra.get_width() // 2, Y_PISO + 4))

    lienzo.blit(sprite, (X_CORALINE - sprite.get_width() // 2, Y_PISO + 8 - sprite.get_height()))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    dibujar_cuarto(lienzo)
    dibujar_cama(lienzo)
    dibujar_coraline(lienzo)

    brillo(lienzo, VENTANA.center, 70, (170, 190, 240), 45)
    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_cobija(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA COBIJA CON LOS DOS BULTOS (MAMA Y PAPA) QUE SUBEN Y BAJAN AL RESPIRAR."""

    respira = int(math.sin(tiempo * 1.6) * 1.5)
    claro = mezclar(COLOR_COBIJA, (255, 255, 255), 0.15)

    pygame.draw.rect(lienzo, COLOR_CONTORNO, CAMA.inflate(2, 2))
    pygame.draw.rect(lienzo, COLOR_COBIJA, CAMA)

    for centro, ancho in [(516, 70), (548, 56)]:
        bulto = pygame.Rect(centro - ancho // 2, CAMA.y - 8 - respira, ancho, 20)
        pygame.draw.ellipse(lienzo, COLOR_CONTORNO, bulto.inflate(2, 2))
        pygame.draw.ellipse(lienzo, COLOR_COBIJA, bulto)
        pygame.draw.arc(lienzo, claro, bulto.inflate(-6, -4), 0.4, 2.6)

    pygame.draw.rect(lienzo, COLOR_COBIJA, (CAMA.x + 1, CAMA.y, CAMA.width - 2, 6))

    # DOBLEZ DE LA SABANA ARRIBA
    pygame.draw.line(lienzo, (210, 214, 230), (CAMA.x + 40, CAMA.y), (CAMA.right - 30, CAMA.y), 2)


def dibujar_ojo_papa(lienzo: pygame.Surface, tiempo: float) -> None:

    """CICLO DE 6 SEGUNDOS: EL OJO SE ABRE, SE ENTRECIERRA DE SUENO Y SE VUELVE A CERRAR."""

    x, y = CABEZA_PAPA[0] - 3, CABEZA_PAPA[1] - 2
    fase = tiempo % 6

    if 1 < fase < 3.5:
        pygame.draw.rect(lienzo, (240, 236, 222), (x - 2, y - 1, 5, 3))
        pygame.draw.rect(lienzo, COLOR_CONTORNO, (x - 1, y - 1, 2, 3))

        if fase > 2.6:
            pygame.draw.rect(lienzo, personajes.PADRE_PIEL_SOMBRA, (x - 2, y - 2, 5, 2))
    else:
        pygame.draw.line(lienzo, COLOR_CONTORNO, (x - 2, y), (x + 2, y))

    pygame.draw.line(lienzo, COLOR_CONTORNO, (x + 5, y), (x + 8, y))       # el otro, siempre cerrado


def dibujar_murmullo(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA RAYITA ONDULADA SALE DE LA BOCA DEL PAPA MIENTRAS TIENE EL OJO ABIERTO."""

    fase = tiempo % 6

    if 1.3 < fase < 3.3:
        x, y = CABEZA_PAPA[0] - 12, CABEZA_PAPA[1] - 4
        for k in range(10):
            lienzo.set_at((x - k, y - int(math.sin(k * 1.2 + tiempo * 8) * 2) - k // 3), (200, 206, 226))


def dibujar_zetas(lienzo: pygame.Surface, tiempo: float) -> None:

    """LAS "Z" QUE SUBEN DE LA MAMA, CADA VEZ MAS GRANDES Y MAS TENUES."""

    for k in range(3):

        fase = (tiempo * 0.4 + k / 3) % 1
        tamano = 3 + int(fase * 3)
        x = CABEZA_MAMA[0] - 6 - int(fase * 14)
        y = CABEZA_MAMA[1] - 16 - int(fase * 34)
        color = mezclar((210, 214, 236), (34, 38, 66), fase)

        pygame.draw.lines(lienzo, color, False, [(x, y), (x + tamano, y), (x, y + tamano), (x + tamano, y + tamano)])


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()
        CAPAS["cabezas"] = crear_cabezas()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_cobija(lienzo, tiempo)
    lienzo.blit(CAPAS["cabezas"], (0, 0))
    dibujar_ojo_papa(lienzo, tiempo)
    dibujar_murmullo(lienzo, tiempo)
    dibujar_zetas(lienzo, tiempo)

    mostrar(ventana, lienzo)
