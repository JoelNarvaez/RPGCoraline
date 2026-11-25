"""FONDO DIBUJADO CON CODIGO: DOS PUNTITOS ROJOS DEBAJO DEL SILLON.

La sala de sala_tele.py a medianoche: todo apagado, solo entra la luz de la
luna por la ventana. Coraline, en pijama (la de pasillo_noche.py), mira el
hueco oscuro debajo del sillon, donde se metio algo pequeno. Ahi brillan dos
puntitos rojos que se apagan, y sale una cancioncita que no se entiende. Se
usa en cap01_r24.

Lo que se mueve: los ojitos rojos (se prenden, parpadean y se apagan) y las
notitas oscuras que salen de debajo del sillon.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import brillo, mezclar, orillas_oscuras, mostrar
from interfaz.fondos import sala_tele
from interfaz.fondos import pasillo_noche

Y_PISO = sala_tele.Y_PISO
SOFA = sala_tele.SOFA
VENTANA = sala_tele.VENTANA
HUECO = pygame.Rect(SOFA.x + 9, Y_PISO - 9, SOFA.width - 18, 9)     # lo oscuro debajo del sillon
X_CORALINE = 536
OJITOS = (HUECO.x + 52, HUECO.y + 4)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    sala_tele.dibujar_sala(lienzo)
    pygame.draw.rect(lienzo, (16, 18, 22), sala_tele.PANTALLA)

    # DE NOCHE: TODO MAS OSCURO Y AZUL
    lienzo.fill((70, 84, 130), special_flags=pygame.BLEND_MULT)

    # LA VENTANA CON CIELO DE NOCHE Y LUNA
    pygame.draw.rect(lienzo, (16, 22, 52), VENTANA)
    pygame.draw.circle(lienzo, (226, 230, 240), (VENTANA.x + 48, VENTANA.y + 22), 8)
    pygame.draw.line(lienzo, (20, 40, 46), VENTANA.midtop, VENTANA.midbottom, 2)
    pygame.draw.line(lienzo, (20, 40, 46), VENTANA.midleft, VENTANA.midright, 2)

    # LUZ DE LUNA QUE CAE AL PISO
    luz = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(luz, (150, 170, 230, 26), [(VENTANA.x, VENTANA.bottom), (VENTANA.right, VENTANA.bottom),
                                                    (VENTANA.right + 70, ALTO), (VENTANA.x + 40, ALTO)])
    lienzo.blit(luz, (0, 0))

    # EL HUECO NEGRO DEBAJO DEL SILLON
    pygame.draw.rect(lienzo, (4, 4, 8), HUECO)

    # CORALINE EN PIJAMA MIRANDO HACIA EL SILLON (A LA IZQUIERDA)
    sprite = pygame.transform.flip(pasillo_noche.sprite_pijama(), True, False)
    sombra = pygame.Surface((sprite.get_width() + 6, 6), pygame.SRCALPHA)
    pygame.draw.ellipse(sombra, (0, 0, 0, 120), sombra.get_rect())
    lienzo.blit(sombra, (X_CORALINE - sombra.get_width() // 2, Y_PISO + 4))
    lienzo.blit(sprite, (X_CORALINE - sprite.get_width() // 2, Y_PISO + 8 - sprite.get_height()))

    brillo(lienzo, (VENTANA.centerx, VENTANA.centery), 70, (170, 190, 240), 45)
    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_ojitos(lienzo: pygame.Surface, tiempo: float) -> None:

    """CICLO DE 5 SEGUNDOS: LOS OJITOS SE PRENDEN, PARPADEAN UNA VEZ, MIRAN A CORALINE Y SE APAGAN."""

    fase = tiempo % 5

    if fase > 3.2 or 1.4 < fase < 1.55:
        return

    mira = 1 if fase > 2 else 0
    x, y = OJITOS

    for dx in [0, 6]:
        pygame.draw.rect(lienzo, (236, 44, 44), (x + dx + mira, y, 2, 2))
        lienzo.set_at((x + dx + mira, y), (255, 160, 150))


def dibujar_notas(lienzo: pygame.Surface, tiempo: float) -> None:

    """NOTITAS ROJIZAS QUE SALEN DE DEBAJO DEL SILLON: LA CANCIONCITA QUE NO SE ENTIENDE."""

    for k in range(3):

        fase = (tiempo * 0.4 + k / 3) % 1
        x = OJITOS[0] + 10 + k * 8 + int(fase * 26) + int(math.sin(tiempo * 4 + k) * 2)
        y = HUECO.y - int(fase * 40)
        color = mezclar((200, 90, 100), (40, 44, 70), fase)

        pygame.draw.rect(lienzo, color, (x, y, 2, 2))
        pygame.draw.line(lienzo, color, (x + 1, y), (x + 1, y - 4))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_ojitos(lienzo, tiempo)
    dibujar_notas(lienzo, tiempo)

    mostrar(ventana, lienzo)
