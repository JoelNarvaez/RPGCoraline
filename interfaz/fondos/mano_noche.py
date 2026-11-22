"""FONDO DIBUJADO CON CODIGO: LA MANO CORRE POR EL PISO DEL CUARTO, DE NOCHE.

El cuarto de verdad de Coraline (el de valentia_gato.py, cap. 5): pared azul
con estrellitas, la ventana con la luna, el buro con el telefono rojo y la
cama de colcha de parches. Ahora Coraline esta acostada, tapada hasta el
cuello y con los ojos cerrados, y la llave negra le cuelga del cordel junto a
la almohada. Por el piso, entre la luz de la luna, viene corriendo la mano
derecha de la otra madre (personajes.py): blanca como hueso, con unas rojas y
demasiados dedos. Va directo a la cama. Se usa en cap12_n05 y en su rama
cap12_r05.

Lo que se mueve (ciclo de 8 segundos): la mano que cruza el piso, se detiene
a "escuchar" tamborileando y sigue; la sombra larga que hace con la luna, la
respiracion de Coraline y el brillo de la llave.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import valentia_gato

Y_PISO = valentia_gato.Y_PISO
Y_CAMA = valentia_gato.Y_CAMA
Y_MANO = Y_PISO + 18                     # la mano corre por el piso, un poco al frente
CABEZA = (606, Y_CAMA - 4)
LLAVE = (592, Y_CAMA + 2)
CICLO = 8.0

CAPAS = {}


def dibujar_coraline_acostada(lienzo: pygame.Surface) -> None:

    """CORALINE BOCA ARRIBA CON LOS OJOS CERRADOS: LA CABEZA EN LA ALMOHADA Y EL CUERPO BAJO LA COLCHA."""

    sprite = personajes.sprite_coraline_ojos_cerrados(True)
    cabeza = sprite.subsurface(pygame.Rect(0, 0, sprite.get_width(), 33)).copy()
    cabeza = pygame.transform.rotate(cabeza, 90)
    lienzo.blit(cabeza, (CABEZA[0] - cabeza.get_width() // 2, CABEZA[1] - cabeza.get_height() // 2 - 4))

    # EL BULTO DEL CUERPO DEBAJO DE LA COLCHA
    bulto = pygame.Rect(532, Y_CAMA - 9, 68, 18)
    pygame.draw.ellipse(lienzo, COLOR_CONTORNO, bulto.inflate(2, 2))
    pygame.draw.ellipse(lienzo, (150, 80, 96), bulto)
    for x in range(bulto.x + 8, bulto.right - 4, 14):
        pygame.draw.line(lienzo, (190, 150, 80), (x, bulto.y + 2), (x, bulto.bottom - 3), 2)
    # EL DOBLEZ DE LA SABANA LE TAPA EL CUELLO
    pygame.draw.rect(lienzo, COLOR_CONTORNO, (bulto.right - 9, bulto.y - 1, 7, bulto.height + 2))
    pygame.draw.rect(lienzo, (226, 218, 206), (bulto.right - 8, bulto.y, 5, bulto.height))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    valentia_gato.dibujar_cuarto(lienzo)
    valentia_gato.dibujar_luz_de_luna(lienzo)
    valentia_gato.dibujar_cama(lienzo)
    valentia_gato.dibujar_buro(lienzo)
    dibujar_coraline_acostada(lienzo)

    # MAS OSCURO QUE EN EL CAP. 5: YA ES MUY TARDE
    lienzo.fill((170, 176, 210), special_flags=pygame.BLEND_MULT)
    brillo(lienzo, (valentia_gato.VENTANA.centerx + 40, Y_PISO + 20), 90, (170, 190, 240), 40)

    orillas_oscuras(lienzo)

    return lienzo


def posicion_mano(tiempo: float) -> tuple:

    """DONDE VA LA MANO: CORRE, SE DETIENE A ESCUCHAR Y SIGUE HACIA LA CAMA. REGRESA (x, quieta)."""

    fase = tiempo % CICLO
    inicio, fin = 250, 520

    if fase < 3:
        return (inicio + int((fin - inicio) * 0.5 * fase / 3), False)
    if fase < 4.5:
        return (inicio + (fin - inicio) // 2, True)
    if fase < 7:
        return (inicio + int((fin - inicio) * (0.5 + 0.5 * (fase - 4.5) / 2.5)), False)
    return (fin, True)


def dibujar_mano(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA MANO Y SU SOMBRA LARGA (LA LUNA LA ESTIRA HACIA LA PARED)."""

    x, quieta = posicion_mano(tiempo)

    sombra = pygame.Surface((80, 10), pygame.SRCALPHA)
    pygame.draw.polygon(sombra, (0, 0, 0, 70), [(0, 10), (30, 0), (80, 0), (50, 10)])
    lienzo.blit(sombra, (x - 10, Y_MANO - 12))

    reloj = tiempo if not quieta else tiempo * 0.2
    personajes.dibujar_mano_otra_madre(lienzo, x, Y_MANO, True, reloj)

    # CUANDO SE DETIENE, TAMBORILEA LOS DEDOS: RAYITAS DE GOLPECITOS
    if quieta and int(tiempo * 6) % 2 == 0:
        for dx in [6, 10]:
            pygame.draw.line(lienzo, (220, 220, 230), (x + dx, Y_MANO + 2), (x + dx + 2, Y_MANO + 5))


def dibujar_respiracion(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL BULTO SUBE Y BAJA UN PIXEL: CORALINE FINGE QUE DUERME, RESPIRANDO DESPACIO."""

    if math.sin(tiempo * 1.3) > 0:
        pygame.draw.line(lienzo, (170, 96, 110), (544, Y_CAMA - 10), (586, Y_CAMA - 10))


def dibujar_llave(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA LLAVE NEGRA EN SU CORDEL, JUNTO AL CUELLO DE CORALINE, CON UN DESTELLO."""

    pygame.draw.line(lienzo, (210, 200, 190), (CABEZA[0] - 8, CABEZA[1] + 6), LLAVE)
    pygame.draw.circle(lienzo, (20, 18, 24), LLAVE, 2)
    pygame.draw.line(lienzo, (20, 18, 24), (LLAVE[0] - 1, LLAVE[1]), (LLAVE[0] - 8, LLAVE[1]), 2)
    lienzo.set_at((LLAVE[0] - 7, LLAVE[1] + 2), (20, 18, 24))
    if (tiempo % 2.2) < 0.25:
        lienzo.set_at((LLAVE[0] - 3, LLAVE[1] - 2), (255, 255, 240))
        lienzo.set_at((LLAVE[0] - 3, LLAVE[1] - 3), (200, 210, 240))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_respiracion(lienzo, tiempo)
    dibujar_llave(lienzo, tiempo)
    dibujar_mano(lienzo, tiempo)

    mostrar(ventana, lienzo)
