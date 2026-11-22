"""PARTES COMPARTIDAS DEL CAPITULO 10: EL ATICO DEL OTRO MUNDO.

Es el atico del anciano de atico_ratones.py (cap. 2), pero en el otro mundo y
cuando a la otra madre ya se le acaba el truco: las tablas estan mas oscuras,
la luz es morada y verdosa (huele a especias podridas), el papel tapiz se
despega y en las vigas hay telaranas. No hay circo de ratones: solo ratas
negras de ojos rojos.

Lo usan atico_voz, atico_ratas y hombre_ratas:
  - crear_cuarto(): el cuarto sin personajes, ya teñido (se guarda armado).
  - dibujar_neblina(lienzo, tiempo): el aire verdoso que flota (las especias podridas).
  - dibujar_ojos_rojos(lienzo, tiempo, puntos): pares de ojos que parpadean en lo oscuro.
  - dibujar_ratas_corriendo(lienzo, tiempo, carriles): ratas que cruzan el piso.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mezclar, brillo
from interfaz.fondos import atico_ratones
from interfaz.fondos import personajes

Y_PISO = atico_ratones.Y_PISO
TRAGALUZ = atico_ratones.TRAGALUZ
TRAMPILLA = pygame.Rect(388, Y_PISO + 4, 64, 14)     # el hueco de la escalera por donde sube Coraline

COLOR_NEBLINA = (120, 170, 96)
COLOR_TINTE = (150, 120, 176)                         # luz morada del otro mundo

CAPAS = {}


def dibujar_papel_despegado(lienzo: pygame.Surface) -> None:

    """TIRAS DE PAPEL TAPIZ QUE SE DESPEGAN Y CUELGAN, CON MANCHAS DE HUMEDAD."""

    for x, largo in [(70, 40), (190, 26), (306, 52), (470, 34), (602, 46)]:
        arriba = 150 - int(x * 120 / ANCHO) + 4
        pygame.draw.polygon(lienzo, (170, 146, 110), [(x, arriba), (x + 10, arriba), (x + 14, arriba + largo),
                                                      (x + 3, arriba + largo - 6)])
        pygame.draw.line(lienzo, (96, 76, 60), (x + 10, arriba), (x + 14, arriba + largo))


def dibujar_telaranas(lienzo: pygame.Surface) -> None:

    """TELARANAS EN LAS ESQUINAS DE LAS VIGAS."""

    color = (196, 190, 210)

    for cx, cy, lado in [(4, 4, 1), (ANCHO - 4, 4, -1), (238, 4, 1)]:
        for i in range(5):
            angulo = i * 0.35
            fin = (cx + lado * int(math.cos(angulo) * 46), cy + int(math.sin(angulo) * 46))
            pygame.draw.line(lienzo, color, (cx, cy), fin)
        for r in [14, 26, 38]:
            puntos = []
            for i in range(5):
                angulo = i * 0.35
                puntos.append((cx + lado * int(math.cos(angulo) * r), cy + int(math.sin(angulo) * r) + 2))
            pygame.draw.lines(lienzo, color, False, puntos)


def dibujar_trampilla(lienzo: pygame.Surface) -> None:

    """EL HUECO DE LA ESCALERA EN EL PISO, CON LA TAPA LEVANTADA Y LUZ QUE SUBE DE ABAJO."""

    pygame.draw.rect(lienzo, (14, 10, 18), TRAMPILLA)
    pygame.draw.rect(lienzo, (40, 28, 26), TRAMPILLA, 2)

    for i in range(3):
        pygame.draw.line(lienzo, (70, 50, 40), (TRAMPILLA.x + 6, TRAMPILLA.y + 4 + i * 4),
                         (TRAMPILLA.right - 6, TRAMPILLA.y + 4 + i * 4))

    tapa = [(TRAMPILLA.x, TRAMPILLA.y), (TRAMPILLA.right, TRAMPILLA.y),
            (TRAMPILLA.right - 4, TRAMPILLA.y - 26), (TRAMPILLA.x + 4, TRAMPILLA.y - 26)]
    pygame.draw.polygon(lienzo, (66, 46, 36), tapa)
    pygame.draw.polygon(lienzo, (30, 20, 18), tapa, 1)
    pygame.draw.line(lienzo, (90, 64, 48), (TRAMPILLA.x + 6, TRAMPILLA.y - 13), (TRAMPILLA.right - 6, TRAMPILLA.y - 13))


def dibujar_cachivaches(lienzo: pygame.Surface) -> None:

    """COSAS VIEJAS DEL ATICO: UN BAUL, CAJAS APILADAS, UN MANIQUI DE COSTURA Y UN CABALLITO ROTO."""

    madera = (110, 80, 56)
    oscuro = (60, 42, 34)

    # BAUL CON TAPA CURVA Y HERRAJES
    baul = pygame.Rect(40, Y_PISO - 30, 56, 30)
    pygame.draw.rect(lienzo, madera, baul)
    pygame.draw.ellipse(lienzo, madera, (baul.x, baul.y - 10, baul.width, 20))
    pygame.draw.rect(lienzo, oscuro, baul, 1)
    for x in [baul.x + 8, baul.right - 10]:
        pygame.draw.line(lienzo, (150, 130, 90), (x, baul.y - 8), (x, baul.bottom - 1), 2)
    pygame.draw.rect(lienzo, (170, 150, 100), (baul.centerx - 3, baul.y + 2, 6, 5))

    # CAJAS DE CARTON APILADAS, UNA ABIERTA
    for x, y, w, h in [(120, Y_PISO - 34, 46, 34), (128, Y_PISO - 58, 34, 24), (176, Y_PISO - 22, 30, 22)]:
        pygame.draw.rect(lienzo, (150, 116, 76), (x, y, w, h))
        pygame.draw.rect(lienzo, (96, 70, 46), (x, y, w, h), 1)
        pygame.draw.line(lienzo, (190, 170, 130), (x + w // 2, y), (x + w // 2, y + 6), 2)
    pygame.draw.polygon(lienzo, (130, 100, 66), [(176, Y_PISO - 22), (170, Y_PISO - 30), (190, Y_PISO - 26)])

    # MANIQUI DE COSTURA (SIN CABEZA) CON UNA TELA ENCIMA
    pygame.draw.line(lienzo, oscuro, (262, Y_PISO - 40), (262, Y_PISO - 2), 2)
    pygame.draw.line(lienzo, oscuro, (252, Y_PISO - 1), (272, Y_PISO - 1), 2)
    pygame.draw.ellipse(lienzo, (150, 120, 120), (248, Y_PISO - 92, 28, 54))
    pygame.draw.rect(lienzo, (130, 100, 100), (256, Y_PISO - 98, 12, 8))
    pygame.draw.polygon(lienzo, (186, 176, 186), [(246, Y_PISO - 84), (270, Y_PISO - 90), (282, Y_PISO - 52),
                                                  (262, Y_PISO - 40)])

    # CABALLITO DE MECER ROTO, DE LADO
    pygame.draw.arc(lienzo, oscuro, (300, Y_PISO - 14, 60, 22), 0.2, 2.9, 3)
    pygame.draw.rect(lienzo, (170, 120, 90), (312, Y_PISO - 34, 30, 12))
    pygame.draw.rect(lienzo, (170, 120, 90), (338, Y_PISO - 46, 10, 16))
    pygame.draw.line(lienzo, oscuro, (316, Y_PISO - 22), (318, Y_PISO - 8), 2)
    pygame.draw.line(lienzo, oscuro, (338, Y_PISO - 22), (336, Y_PISO - 8), 2)
    pygame.draw.line(lienzo, (60, 40, 30), (346, Y_PISO - 46), (350, Y_PISO - 36), 2)


def crear_cuarto() -> pygame.Surface:

    """EL ATICO DEL CAP. 2 CON LUZ MORADA, PAPEL DESPEGADO, TELARANAS Y LA TRAMPILLA (SE GUARDA)."""

    if "cuarto" in CAPAS:
        return CAPAS["cuarto"]

    lienzo = pygame.Surface((ANCHO, ALTO))
    atico_ratones.dibujar_cuarto(lienzo)
    dibujar_papel_despegado(lienzo)
    dibujar_cachivaches(lienzo)

    # TODO SE TINE DE MORADO Y SE OSCURECE (MULTIPLICAR EL COLOR)
    lienzo.fill(COLOR_TINTE, special_flags=pygame.BLEND_MULT)
    lienzo.fill((190, 190, 190), special_flags=pygame.BLEND_MULT)

    # EL TRAGALUZ YA NO TIENE CIELO: SOLO BLANCO, COMO EN EL FIN DEL MUNDO
    pygame.draw.rect(lienzo, (226, 222, 232), TRAGALUZ)
    pygame.draw.line(lienzo, (40, 30, 34), TRAGALUZ.midtop, TRAGALUZ.midbottom, 3)
    brillo(lienzo, TRAGALUZ.center, 70, (210, 200, 230), 30)

    dibujar_telaranas(lienzo)
    dibujar_trampilla(lienzo)

    # EL FONDO DEL ATICO (A LA DERECHA) SE PIERDE EN LA OSCURIDAD
    sombra = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    for i in range(40):
        x = ANCHO - 200 + i * 5
        pygame.draw.rect(sombra, (6, 4, 10, min(230, i * 7)), (x, 0, 5, ALTO))
    lienzo.blit(sombra, (0, 0))

    CAPAS["cuarto"] = lienzo

    return lienzo


def dibujar_luz_trampilla(lienzo: pygame.Surface, tiempo: float) -> None:

    """LUZ TIBIA QUE SUBE POR EL HUECO DE LA ESCALERA (LO UNICO CALIDO DEL CUARTO)."""

    if "luz_trampilla" not in CAPAS:
        capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        brillo(capa, (TRAMPILLA.centerx, TRAMPILLA.y), 70, (230, 170, 110), 70)
        CAPAS["luz_trampilla"] = capa

    capa = CAPAS["luz_trampilla"].copy()
    capa.set_alpha(200 + int(math.sin(tiempo * 3) * 40))
    lienzo.blit(capa, (0, 0))


def dibujar_neblina(lienzo: pygame.Surface, tiempo: float) -> None:

    """AIRE VERDOSO QUE FLOTA DESPACIO: EL OLOR A ESPECIAS PODRIDAS."""

    if "neblina" not in CAPAS:
        capa = pygame.Surface((ANCHO * 2, 120), pygame.SRCALPHA)
        for i in range(60):
            x = (i * 53) % (ANCHO * 2)
            y = 70 + (i * 37) % 40
            r = 24 + (i * 13) % 30
            pygame.draw.ellipse(capa, COLOR_NEBLINA + (9,), (x - r, y - r // 3, r * 2, r * 2 // 3))
        CAPAS["neblina"] = capa

    capa = CAPAS["neblina"]
    corrimiento = int(tiempo * 8) % ANCHO
    lienzo.blit(capa, (-corrimiento, Y_PISO - 100))
    lienzo.blit(capa, (-corrimiento - ANCHO * 2, Y_PISO - 100))


def dibujar_ojos_rojos(lienzo: pygame.Surface, tiempo: float, puntos: list) -> None:

    """PARES DE OJOS ROJOS QUE SE PRENDEN Y SE APAGAN EN LO OSCURO, CADA UNO A SU RITMO."""

    for i, (x, y) in enumerate(puntos):
        fase = (tiempo * 0.7 + i * 0.37) % 3
        if fase > 2.2:
            continue
        parpadea = (tiempo + i) % 2.6 < 0.12
        if parpadea:
            continue
        color = mezclar((120, 10, 20), (255, 60, 60), min(fase, 2.2 - fase, 0.5) * 2)
        pygame.draw.rect(lienzo, color, (x, y, 2, 1))
        pygame.draw.rect(lienzo, color, (x + 4, y, 2, 1))


def dibujar_ratas_corriendo(lienzo: pygame.Surface, tiempo: float, carriles: list) -> None:

    """RATAS QUE CRUZAN DE UN LADO A OTRO. carriles: (y_piso, velocidad, cuantas, desfase)."""

    for y, velocidad, cuantas, desfase in carriles:
        for i in range(cuantas):
            recorrido = ANCHO + 80
            x = int((tiempo * velocidad + desfase + i * recorrido / cuantas) % recorrido) - 40
            if velocidad < 0:
                x = ANCHO - x
            personajes.dibujar_rata_negra(lienzo, x, y, velocidad > 0, tiempo + i)
