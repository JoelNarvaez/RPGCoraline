"""FONDO DIBUJADO CON CODIGO: EL GATO LE ARANA LA CARA Y CORALINE HUYE POR EL PASILLO.

El pasillo que une los dos departamentos, visto de lado: bajo, frio y azul,
con las paredes como costillas de madera vieja y escarcha en las orillas. Al
fondo a la derecha esta la puerta pequena abierta, con la luz calida del
salon de la otra madre: ahi esta ella, con el gato negro pegado a la cara
aranandola (rayones rojos); manotea con los brazos abiertos y su grito sale
en zigzag. Coraline corre hacia la izquierda, hacia su casa, con la bola de
nieve apretada contra el pecho; su aliento hace vaho por el frio. Se usa en cap11_n04 y
en su rama cap11_r04.

Lo que se mueve: Coraline corriendo (sube y baja), las rayitas de velocidad,
el vaho, el gato que se sacude sobre la otra madre, los rayones, el grito y
la escarcha que brilla.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mezclar, degradado, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_otro

Y_PISO = 300
X_CORALINE = 430
X_MADRE = 588
PUERTA = pygame.Rect(552, 108, 76, Y_PISO - 108)

COLOR_PARED = (40, 58, 84)
COLOR_COSTILLA = (58, 80, 110)
COLOR_ESCARCHA = (196, 220, 240)

CAPAS = {}


def dibujar_pasillo(lienzo: pygame.Surface) -> None:

    """PASILLO BAJO Y FRIO: TECHO CURVO, COSTILLAS DE MADERA, PISO DE TABLAS Y ESCARCHA."""

    lienzo.fill((8, 10, 18))
    degradado(lienzo, pygame.Rect(0, 60, ANCHO, Y_PISO - 60), (20, 28, 44), COLOR_PARED, 10)

    # TECHO EN ARCO
    pygame.draw.rect(lienzo, (12, 16, 26), (0, 0, ANCHO, 64))
    for x in range(0, ANCHO, 4):
        caida = int(math.sin(x / ANCHO * math.pi) * 10)
        pygame.draw.line(lienzo, (16, 22, 34), (x, 56 + caida), (x, 66 + caida))

    # COSTILLAS DE MADERA CADA TANTO, CON ESCARCHA EN LA ORILLA DE ARRIBA
    for x in range(20, PUERTA.x - 10, 46):
        pygame.draw.rect(lienzo, COLOR_COSTILLA, (x, 62, 8, Y_PISO - 62))
        pygame.draw.line(lienzo, mezclar(COLOR_COSTILLA, (0, 0, 0), 0.4), (x + 7, 62), (x + 7, Y_PISO))
        for y in range(70, Y_PISO, 13):
            lienzo.set_at((x + 1 + (y // 13) % 5, y), COLOR_ESCARCHA)

    # PISO DE TABLAS
    degradado(lienzo, pygame.Rect(0, Y_PISO, ANCHO, ALTO - Y_PISO), (44, 52, 70), (14, 16, 24), 5)
    y = Y_PISO + 4
    separacion = 6
    while y < ALTO:
        pygame.draw.line(lienzo, (24, 28, 40), (0, y), (ANCHO, y))
        y = y + separacion
        separacion = separacion + 2

    # ESCARCHA EN EL ZOCLO
    for x in range(0, PUERTA.x, 3):
        alto = 1 + (x * 7) % 4
        pygame.draw.line(lienzo, mezclar(COLOR_ESCARCHA, COLOR_PARED, 0.4), (x, Y_PISO - alto), (x, Y_PISO))


def dibujar_puerta(lienzo: pygame.Surface) -> None:

    """LA PUERTA ABIERTA AL SALON DE LA OTRA MADRE: TAPIZ COLOR VINO Y LUZ CALIDA."""

    pygame.draw.rect(lienzo, (30, 20, 22), PUERTA.inflate(10, 6).move(0, -3))
    adentro = pygame.Surface(PUERTA.size)
    salon = pygame.Surface((ANCHO, ALTO))
    salon_otro.dibujar_pared(salon)
    adentro.blit(salon, (0, 0), PUERTA.move(-160, 0))
    lienzo.blit(adentro, PUERTA.topleft)
    pygame.draw.rect(lienzo, (70, 40, 36), (PUERTA.x, Y_PISO - 2, PUERTA.width, 4))

    # LA LUZ DEL SALON SE DERRAMA SOBRE EL PISO DEL PASILLO
    luz = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(luz, (255, 190, 120, 40), [(PUERTA.x, Y_PISO), (PUERTA.right, Y_PISO),
                                                    (PUERTA.right - 40, ALTO), (PUERTA.x - 140, ALTO)])
    lienzo.blit(luz, (0, 0))
    brillo(lienzo, PUERTA.center, 120, (255, 180, 110), 50)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    dibujar_pasillo(lienzo)
    dibujar_puerta(lienzo)

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "brazos_abiertos")
    pegar_con_contorno(lienzo, capa)

    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_gato_en_la_cara(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GATO PEGADO A LA CARA DE LA OTRA MADRE: SE SACUDE, ARANA Y LE TAPA LOS BOTONES."""

    sacude = int(math.sin(tiempo * 22) * 2)
    cx, cy = X_MADRE + sacude, 140

    negro = personajes.GATO_COLORES["N"]
    capa = pygame.Surface((50, 44), pygame.SRCALPHA)
    pygame.draw.ellipse(capa, negro, (8, 12, 30, 20))
    for lado in [-1, 1]:
        pygame.draw.polygon(capa, negro, [(23 + lado * 10, 14), (23 + lado * 4, 10), (23 + lado * 11, 4)])
    # PATAS ABIERTAS CON LAS UNAS DE FUERA
    for (px, py), (qx, qy) in [((12, 20), (2, 14)), ((34, 20), (46, 12)), ((14, 28), (4, 38)), ((32, 28), (44, 38))]:
        pygame.draw.line(capa, negro, (px, py), (qx, qy), 3)
        capa.set_at((qx, qy), (240, 240, 240))
    cola = int(math.sin(tiempo * 9) * 6)
    pygame.draw.lines(capa, negro, False, [(22, 30), (24 + cola, 38), (20 + cola, 43)], 3)
    pygame.draw.rect(capa, personajes.COLORES_OJO_GATO["B"], (17, 17, 3, 2))
    pygame.draw.rect(capa, personajes.COLORES_OJO_GATO["B"], (26, 17, 3, 2))
    capa = personajes.con_contorno(capa)

    lienzo.blit(capa, (cx - capa.get_width() // 2, cy - capa.get_height() // 2))

    # RAYONES ROJOS QUE APARECEN Y SE BORRAN
    for k in range(3):
        fase = (tiempo * 2 + k / 3) % 1
        if fase > 0.5:
            continue
        x = cx - 14 + k * 9
        y = cy - 14 + (k * 5) % 9
        largo = int(fase * 2 * 12)
        pygame.draw.line(lienzo, (220, 40, 50), (x, y), (x + largo // 2, y + largo), 1)


def dibujar_grito(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GRITO DE LA OTRA MADRE: ZIGZAGS QUE SALEN DE LA PUERTA HACIA EL PASILLO."""

    for k in range(3):
        fase = (tiempo * 1.2 + k / 3) % 1
        x = PUERTA.x - 6 - int(fase * 90)
        y = 120 + k * 14
        color = mezclar((240, 220, 230), COLOR_PARED, fase)
        puntos = []
        for i in range(6):
            puntos.append((x - i * 4, y + (3 if i % 2 else -3)))
        pygame.draw.lines(lienzo, color, False, puntos)


def dibujar_coraline(lienzo: pygame.Surface, tiempo: float) -> None:

    """CORALINE CORRIENDO HACIA LA IZQUIERDA CON LA BOLA DE NIEVE CONTRA EL PECHO."""

    salto = abs(int(math.sin(tiempo * 9) * 4))
    sprite = personajes.sprite_coraline_chica(False)
    inclinada = pygame.transform.rotate(sprite, 6)

    sombra = pygame.Surface((40, 8), pygame.SRCALPHA)
    pygame.draw.ellipse(sombra, (0, 0, 0, 110 - salto * 10), sombra.get_rect())
    lienzo.blit(sombra, (X_CORALINE - 20, Y_PISO - 4))
    lienzo.blit(inclinada, (X_CORALINE - inclinada.get_width() // 2, Y_PISO - inclinada.get_height() - salto))

    # LA BOLA DE NIEVE (CHIQUITA) EN SUS MANOS
    salon_otro.dibujar_bola_nieve(lienzo, (X_CORALINE - 12, Y_PISO - 48 - salto), 6, tiempo)

    # RAYITAS DE VELOCIDAD DETRAS DE ELLA
    for k in range(4):
        y = Y_PISO - 80 + k * 18
        largo = 10 + int((math.sin(tiempo * 14 + k * 2) + 1) * 6)
        x = X_CORALINE + 26 + (k % 2) * 6
        pygame.draw.line(lienzo, (150, 170, 200), (x, y), (x + largo, y))

    # VAHO: EL ALIENTO SE VE POR EL FRIO
    fase = (tiempo * 1.5) % 1
    vx = X_CORALINE - 22 - int(fase * 14)
    vy = Y_PISO - 72 - int(fase * 6)
    vaho = pygame.Surface((12, 8), pygame.SRCALPHA)
    pygame.draw.ellipse(vaho, (220, 230, 245, int(160 * (1 - fase))), vaho.get_rect())
    lienzo.blit(vaho, (vx - 6, vy - 4))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_gato_en_la_cara(lienzo, tiempo)
    dibujar_grito(lienzo, tiempo)
    dibujar_coraline(lienzo, tiempo)

    mostrar(ventana, lienzo)
