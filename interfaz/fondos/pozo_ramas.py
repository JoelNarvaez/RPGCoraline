"""PARTES COMPARTIDAS POR LOS FONDOS DE LAS RAMAS DEL CAPITULO 13.

Todo se arma con lo que ya existe (jardin_pozo.py, te_pozo.py,
pozo_tablas.py, cocina_sola.py, invitacion_circo.py, personajes.py); aqui
solo esta lo que se repite en las ramas del pozo:

- prado(): el prado de la tarde ya pintado (cielo, lomas y casa a lo lejos).
- atardecer(): el claro con el pozo tapado de pozo_tablas.py, sin Coraline,
  con la hora que se pida ("atardecer", "anochecer" o "noche").
- llave(): la llave negra colgando de su cordel.
- coraline_brazo(): Coraline chica con un brazo levantado sosteniendo algo.
- nina(): una companera de la escuela (el sprite de Coraline chica con
  otro pelo y otro impermeable).
- piedra_grande(): una piedra de rio para tapar el pozo.

Lo que ya existia no cambio.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, capa_vacia, pegar_con_contorno, armar_sprite
from interfaz.fondos import personajes
from interfaz.fondos import jardin_pozo
from interfaz.fondos import pozo_tablas

CAPAS = {}


def prado() -> pygame.Surface:

    """EL PRADO DE LA TARDE DETRAS DE LA CASA (SIN POZO NI PERSONAJES)."""

    if "prado" not in CAPAS:
        lienzo = pygame.Surface((ANCHO, ALTO))
        jardin_pozo.dibujar_cielo(lienzo, "tarde")
        jardin_pozo.dibujar_prado(lienzo, "tarde")
        CAPAS["prado"] = lienzo

    return CAPAS["prado"].copy()


def atardecer(hora: str = "atardecer") -> pygame.Surface:

    """EL CLARO CON EL POZO TAPADO Y LA CASA (pozo_tablas.py). hora: "atardecer", "anochecer" o "noche"."""

    if hora not in CAPAS:
        lienzo = pozo_tablas.crear_fijo()
        if hora == "anochecer":
            lienzo.fill((170, 150, 200), special_flags=pygame.BLEND_MULT)
        elif hora == "noche":
            lienzo.fill((90, 96, 150), special_flags=pygame.BLEND_MULT)
            for k in range(60):
                x = (k * 89) % ANCHO
                y = (k * 37) % 190
                lienzo.set_at((x, y), (230, 230, 250) if k % 3 else (180, 180, 220))
        CAPAS[hora] = lienzo

    return CAPAS[hora].copy()


def llave(lienzo: pygame.Surface, aro: tuple, angulo: float, largo: int = 14) -> tuple:

    """LA LLAVE NEGRA CON CONTORNO CLARO, COLGANDO DE aro HACIA angulo (RADIANES). REGRESA LA PUNTA."""

    punta = (aro[0] + int(math.cos(angulo) * largo), aro[1] + int(math.sin(angulo) * largo))
    lado = (int(-math.sin(angulo) * 4), int(math.cos(angulo) * 4))
    for color, grueso in [((170, 160, 180), 4), ((22, 20, 26), 2)]:
        pygame.draw.circle(lienzo, color, aro, 3, grueso - 1)
        pygame.draw.line(lienzo, color, aro, punta, grueso)
        pygame.draw.line(lienzo, color, punta, (punta[0] + lado[0], punta[1] + lado[1]), grueso)
    return punta


def coraline_brazo(lienzo: pygame.Surface, x: int, y_piso: int, mira_derecha: bool, mano: tuple,
                   sprite: pygame.Surface = None) -> None:

    """CORALINE CHICA (O EL SPRITE QUE SE PASE) CON EL BRAZO DE ADELANTE ESTIRADO HASTA mano."""

    if sprite is None:
        personajes.dibujar_coraline_chica(lienzo, x, y_piso, mira_derecha)
    else:
        sombra = pygame.Surface((sprite.get_width(), 8), pygame.SRCALPHA)
        pygame.draw.ellipse(sombra, (0, 0, 0, 100), sombra.get_rect())
        lienzo.blit(sombra, (x - sombra.get_width() // 2, y_piso - 4))
        lienzo.blit(sprite, (x - sprite.get_width() // 2, y_piso - sprite.get_height()))

    d = 1 if mira_derecha else -1
    capa = capa_vacia()
    hombro = (x + d * 6, y_piso - 52)
    pygame.draw.line(capa, personajes.CORALINE_COLORES["B"], hombro, mano, 5)
    pygame.draw.circle(capa, personajes.CORALINE_COLORES["E"], mano, 3)
    pegar_con_contorno(lienzo, capa)


# PELO, PELO EN SOMBRA, BRILLO DEL PELO, IMPERMEABLE, IMPERMEABLE EN SOMBRA, ORILLA
COLORES_NINAS = {
    "castana": ((120, 70, 40), (80, 46, 26), (160, 104, 64), (200, 70, 70), (150, 46, 50), (110, 40, 40)),
    "rubia": ((230, 196, 90), (190, 150, 60), (250, 230, 150), (90, 150, 110), (60, 110, 80), (50, 90, 70)),
    "pelirroja": ((200, 90, 50), (150, 60, 36), (236, 130, 80), (120, 110, 190), (86, 76, 150), (70, 60, 120)),
}


def nina(quien: str, mira_derecha: bool) -> pygame.Surface:

    """UNA COMPANERA DE LA ESCUELA: EL MISMO DIBUJO DE CORALINE CHICA, CON OTRO PELO Y OTRO IMPERMEABLE."""

    clave = ("nina", quien, mira_derecha)
    if clave not in CAPAS:
        pelo, sombra, brillo, impermeable, impermeable_sombra, orilla = COLORES_NINAS[quien]
        colores = dict(personajes.CORALINE_COLORES)
        colores.update({"D": pelo, "E": sombra, "P": brillo, "B": impermeable, "C": impermeable_sombra, "H": orilla})
        sprite = armar_sprite(personajes.CORALINE_FILAS, colores)
        if not mira_derecha:
            sprite = pygame.transform.flip(sprite, True, False)
        CAPAS[clave] = sprite
    return CAPAS[clave]


def piedra_grande(lienzo: pygame.Surface, centro: tuple, ancho: int) -> None:

    """UNA PIEDRA DE RIO, GRIS Y REDONDEADA, CON SU BRILLO Y SU CONTORNO."""

    alto = ancho * 2 // 3
    rect = pygame.Rect(centro[0] - ancho // 2, centro[1] - alto // 2, ancho, alto)
    pygame.draw.ellipse(lienzo, COLOR_CONTORNO, rect.inflate(2, 2))
    pygame.draw.ellipse(lienzo, (130, 126, 120), rect)
    pygame.draw.ellipse(lienzo, (160, 156, 150), rect.inflate(-ancho // 3, -alto // 2).move(-ancho // 8, -alto // 6))
    pygame.draw.arc(lienzo, (96, 92, 88), rect.inflate(-4, -4), 3.6, 5.8, 2)
