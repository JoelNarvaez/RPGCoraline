"""FONDO DIBUJADO CON CODIGO: LA SEÑORITA SPINK ABRE LA PUERTA EN BATA.

El pasillo de abajo (puerta_vecinas.py) de noche, con el foco amarillo. La
puerta verde de las vecinas esta abierta y adentro se ve una luz tibia. La
señorita Spink se asoma en bata rosa y con gorro de dormir, con los ojos
llenos de sueño. Detras de sus piernas, los perros gruñen con los ojos
rojos. Coraline le cuenta que sus papas no han llegado. Se usa en cap05_r08.

spink_bostezo.py (cap05_r09) usa crear_escena() con la puerta mas cerrada.

Lo que se mueve: los perros gruñen (rayitas rojas), Spink cabecea de sueño
y el foco del pasillo zumba.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, brillo, orillas_oscuras, mostrar
from interfaz.fondos import puerta_vecinas
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = puerta_vecinas.Y_PISO
PUERTA = puerta_vecinas.PUERTA
X_SPINK = PUERTA.centerx + 2
X_CORALINE = 500

BATA = (230, 170, 190)
BATA_SOMBRA = (196, 136, 160)
BATA_LUZ = (246, 200, 214)
GORRO = (244, 240, 236)

CAPAS = {}


def spink_en_bata() -> pygame.Surface:

    """LA SEÑORITA SPINK DE personajes.py CON EL ABRIGO PINTADO DE BATA Y UN GORRO DE DORMIR."""

    capa = capa_vacia()
    personajes.dibujar_spink(capa, X_SPINK, "normal")

    cambios = {personajes.SPINK_ABRIGO: BATA, personajes.SPINK_ABRIGO_SOMBRA: BATA_SOMBRA,
               personajes.SPINK_ABRIGO_LUZ: BATA_LUZ}

    caja = capa.get_bounding_rect()
    for y in range(caja.y, caja.bottom):
        for x in range(caja.x, caja.right):
            color = tuple(capa.get_at((x, y)))
            if color[:3] in cambios:
                capa.set_at((x, y), (*cambios[color[:3]], color[3]))

    # GORRO DE DORMIR CON SU BOLITA, ENCIMA DEL PELO
    arriba = caja.y
    pygame.draw.ellipse(capa, GORRO, (X_SPINK - 16, arriba - 4, 32, 16))
    pygame.draw.polygon(capa, GORRO, [(X_SPINK - 10, arriba), (X_SPINK + 12, arriba + 2), (X_SPINK + 24, arriba + 14)])
    pygame.draw.circle(capa, (240, 150, 170), (X_SPINK + 25, arriba + 16), 3)
    for i in range(5):
        pygame.draw.circle(capa, GORRO, (X_SPINK - 14 + i * 7, arriba + 11), 3)        # olanes

    return capa


def dibujar_puerta_abierta(lienzo: pygame.Surface, abierta: float) -> None:

    """EL HUECO DE LA PUERTA CON LUZ TIBIA ADENTRO Y LA HOJA VERDE ABIERTA HACIA ADENTRO."""

    pygame.draw.rect(lienzo, (60, 40, 30), PUERTA.inflate(6, 4).move(0, -2))
    pygame.draw.rect(lienzo, (150, 90, 70), PUERTA)
    pygame.draw.rect(lienzo, (190, 130, 90), PUERTA.inflate(-12, -30).move(0, 10))
    brillo(lienzo, PUERTA.center, 50, (255, 200, 140), 60)

    ancho_hoja = int(PUERTA.width * (1 - abierta)) + 6
    hoja = pygame.Rect(PUERTA.right - ancho_hoja, PUERTA.y, ancho_hoja, PUERTA.height)
    pygame.draw.rect(lienzo, puerta_vecinas.COLOR_PUERTA, hoja)
    pygame.draw.rect(lienzo, (30, 60, 46), hoja, 1)
    pygame.draw.circle(lienzo, (210, 180, 90), (hoja.x + 4, hoja.centery + 6), 2)


def crear_escena(abierta: float) -> pygame.Surface:

    """EL PASILLO DE NOCHE CON LA PUERTA ABIERTA abierta (0 A 1) Y CORALINE. SPINK VA APARTE."""

    lienzo = pygame.Surface((ANCHO, ALTO))

    puerta_vecinas.dibujar_pasillo(lienzo)
    dibujar_puerta_abierta(lienzo, abierta)

    pygame.draw.line(lienzo, (40, 34, 30), (470, 0), (470, 34))
    pygame.draw.circle(lienzo, (255, 230, 170), (470, 38), 4)

    detalles_ramas.oscurecer(lienzo, (10, 10, 40, 120))
    brillo(lienzo, (470, 60), 110, (255, 210, 140), 50)
    brillo(lienzo, (PUERTA.centerx, PUERTA.bottom - 40), 70, (255, 200, 140), 50)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 2, True)

    return lienzo


def crear_fijo() -> pygame.Surface:

    lienzo = crear_escena(0.75)
    CAPAS["spink"] = spink_en_bata()
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_perros(lienzo: pygame.Surface, tiempo: float) -> None:

    """DOS PERROS ASOMADOS ENTRE LAS PIERNAS DE SPINK Y JUNTO A LA PUERTA, CON OJOS ROJOS Y RAYITAS DE GRUÑIDO."""

    for i, x in enumerate([X_SPINK - 6, ANCHO + 2]):
        personajes.dibujar_perro(lienzo, x, Y_PISO - 2, tiempo, i * 0.7)
        salto = int(abs(math.sin((tiempo + i * 0.7) * 4)) * 3)
        pygame.draw.rect(lienzo, (230, 40, 40), (x - 36, Y_PISO - 2 - salto - 20, 3, 2))

        if math.sin(tiempo * 5 + i) > 0:
            puntos = [(x - 46 + k * 3, Y_PISO - 36 - (k % 2) * 3) for k in range(4)]
            pygame.draw.lines(lienzo, (230, 80, 80), False, puntos, 1)


def dibujar_ojos_dormidos(lienzo: pygame.Surface, x: int) -> None:

    """LOS OJOS DE SPINK CASI CERRADOS: DOS RAYITAS CAIDAS DETRAS DE LOS LENTES."""

    for ojo_x, ojo_y in personajes.ojos_spink(x):
        pygame.draw.line(lienzo, (70, 50, 60), (ojo_x - 2, ojo_y), (ojo_x + 2, ojo_y + 1))


def dibujar_spink(lienzo: pygame.Surface, tiempo: float) -> None:

    """SPINK CABECEA DE SUEÑO (BAJA UN PIXEL DE VEZ EN CUANDO) CON LOS OJOS CERRADITOS."""

    cabeceo = 1 if tiempo % 3 > 2.3 else 0
    lienzo.blit(CAPAS["spink"], (0, cabeceo))
    dibujar_ojos_dormidos(lienzo, X_SPINK)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_spink(lienzo, tiempo)
    dibujar_perros(lienzo, tiempo)

    mostrar(ventana, lienzo)
