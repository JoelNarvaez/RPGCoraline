"""FONDO DIBUJADO CON CODIGO: EL OTRO ANCIANO, HECHO DE RATAS.

En el atico del otro mundo (atico_otro.py) espera el otro anciano: alto y
flaco como el de verdad (atico_ratones.py), con bigote y ojos de boton, pero
todo el cuerpo es un monton de ratas negras amontonadas con forma de hombre.
Cada vez que habla se desarma: las ratas se caen desde la cabeza hasta los
pies, corren por el piso y luego vuelven a trepar a su lugar.

Coraline lo mira con la piedra en el ojo. En el circulo de arriba se ve lo que
ella ve por el agujero: todo gris, menos algo que brilla como estrella junto a
la puerta, en las garras de la rata mas grande. Se usa en cap10_n02 y en su
rama cap10_r02.

Lo que se mueve: las ratas del cuerpo (tiemblan, se caen y vuelven), los
botones, la rata grande con la canica que brilla y los ojos rojos.
"""

import math
import random

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import piedra
from interfaz.fondos import atico_otro

Y_PISO = atico_otro.Y_PISO
X_CORALINE = 350
X_HOMBRE = 520
PIEDRA = (X_CORALINE + 12, Y_PISO - 76)          # la piedra delante de su ojo
VISTA = (556, 70)                                  # el circulo de lo que se ve por la piedra
RADIO_VISTA = 40
PUERTA = pygame.Rect(596, Y_PISO - 104, 40, 104)

OJOS = [(560, 230), (612, 196), (474, 150)]

CICLO = 9.0          # segundos: 5 entero, 2 se cae, 2 se vuelve a armar

CAPAS = {}


# --------------------------------------------------
# EL CUERPO: UNA LISTA DE LUGARES, CADA UNO CON UNA RATA
# --------------------------------------------------

def dentro_del_cuerpo(x: int, y: int) -> bool:

    """SILUETA DEL ANCIANO (ALTO, FLACO, PANZA REDONDA, BRAZOS LARGOS). x RELATIVA AL CENTRO, y AL PISO."""

    if -70 <= y <= 0:
        return abs(abs(x) - 8) <= 5                                    # piernas
    if -150 <= y < -70:
        return (x / 24) ** 2 + ((y + 108) / 44) ** 2 <= 1              # panza
    if -150 <= y <= -78 and 24 <= abs(x) <= 32:
        return True                                                    # brazos colgando
    if -158 <= y < -150:
        return abs(x) <= 8                                             # cuello
    if -196 <= y < -158:
        return (x / 11) ** 2 + ((y + 177) / 20) ** 2 <= 1              # cabeza larga
    return False


def crear_cuerpo() -> list:

    """REPARTE LAS RATAS EN LA SILUETA. CADA UNA SABE DONDE CAE CUANDO SE DESARMA (SIEMPRE IGUAL)."""

    azar = random.Random(10)
    ratas = []

    for y in range(-194, 1, 9):
        for x in range(-34, 35, 11):
            xx = x + (5 if (y // 9) % 2 else 0)
            if not dentro_del_cuerpo(xx, y):
                continue
            ratas.append({
                "x": X_HOMBRE + xx,
                "y": Y_PISO + y,
                "mira_derecha": azar.random() < 0.5,
                "altura": -y / 196,                                    # 1 = la cabeza, se cae primero
                "cae_x": X_HOMBRE + xx + azar.randint(-50, 40),
                "cae_y": Y_PISO + azar.randint(2, 26),
            })

    return ratas


def crear_silueta() -> pygame.Surface:

    """LA FORMA DEL ANCIANO EN NEGRO, PARA QUE DEBAJO DE LAS RATAS SE LEA UN HOMBRE."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    color = (18, 14, 22)
    x, y = X_HOMBRE, Y_PISO

    pygame.draw.rect(capa, color, (x - 13, y - 72, 9, 72))
    pygame.draw.rect(capa, color, (x + 4, y - 72, 9, 72))
    pygame.draw.ellipse(capa, color, (x - 26, y - 154, 52, 90))
    pygame.draw.line(capa, color, (x - 22, y - 140), (x - 32, y - 78), 7)
    pygame.draw.line(capa, color, (x + 22, y - 140), (x + 32, y - 78), 7)
    pygame.draw.rect(capa, color, (x - 5, y - 160, 10, 10))
    pygame.draw.ellipse(capa, color, (x - 12, y - 198, 24, 42))

    return capa


def avance_caida(tiempo: float, altura: float) -> float:

    """0 = EN SU LUGAR, 1 = YA EN EL PISO. PRIMERO CAEN LAS DE ARRIBA Y AL ARMARSE SUBEN AL REVES."""

    fase = tiempo % CICLO

    if fase < 5:
        return 0.0
    if fase < 7:
        return max(0.0, min(1.0, (fase - 5 - (1 - altura) * 1.0) / 0.7))
    return max(0.0, min(1.0, 1 - (fase - 7 - altura * 1.0) / 0.7))


def dibujar_hombre(lienzo: pygame.Surface, tiempo: float) -> None:

    """TODAS LAS RATAS DEL CUERPO, CADA UNA EN SU LUGAR O CAYENDO. AL FINAL VAN LOS BOTONES Y EL BIGOTE."""

    if "cuerpo" not in CAPAS:
        CAPAS["cuerpo"] = crear_cuerpo()
        CAPAS["silueta"] = crear_silueta()

    # LA SOMBRA CON FORMA DE HOMBRE SE BORRA CUANDO SE DESARMA
    silueta = CAPAS["silueta"].copy()
    silueta.set_alpha(int(255 * (1 - avance_caida(tiempo, 0.5))))
    lienzo.blit(silueta, (0, 0))

    entero = True

    for i, rata in enumerate(CAPAS["cuerpo"]):

        f = avance_caida(tiempo, rata["altura"])
        if f > 0:
            entero = False

        # CAIDA CON UN BRINQUITO: CAE RAPIDO Y AL FINAL CORRE A SU LUGAR DEL PISO
        x = int(rata["x"] + (rata["cae_x"] - rata["x"]) * f)
        y = int(rata["y"] + (rata["cae_y"] - rata["y"]) * f * f)

        # CUANDO ESTA ARMADO, LAS RATAS SE REMUEVEN UN POQUITO (ESTA HABLANDO)
        if f == 0:
            y = y + int(math.sin(tiempo * 7 + i * 1.3) * 0.8)

        personajes.dibujar_rata_negra(lienzo, x, y, rata["mira_derecha"], tiempo + i * 0.1)

    if entero:
        dibujar_cara(lienzo, tiempo)


def dibujar_cara(lienzo: pygame.Surface, tiempo: float) -> None:

    """OJOS DE BOTON Y EL BIGOTE LARGO DE PELOS DELGADOS (TAMBIEN SON COLAS DE RATA)."""

    personajes.dibujar_botones(lienzo, [(X_HOMBRE - 5, Y_PISO - 182), (X_HOMBRE + 6, Y_PISO - 182)], tiempo)

    mueve = int(math.sin(tiempo * 7) * 1.5)
    for lado in [-1, 1]:
        for k in range(3):
            inicio = (X_HOMBRE + lado * 2, Y_PISO - 170 + k)
            fin = (X_HOMBRE + lado * (20 + k * 3), Y_PISO - 164 + k * 2 + mueve)
            pygame.draw.line(lienzo, personajes.RATA_COLA, inicio, fin)


# --------------------------------------------------
# PARTE FIJA
# --------------------------------------------------

def dibujar_puerta(lienzo: pygame.Surface) -> None:

    """LA PUERTA DEL ATICO, ENTREABIERTA, A LA DERECHA."""

    pygame.draw.rect(lienzo, (8, 6, 10), PUERTA)
    pygame.draw.rect(lienzo, (50, 36, 30), PUERTA, 3)
    pygame.draw.polygon(lienzo, (60, 42, 34), [(PUERTA.x + 3, PUERTA.y + 3), (PUERTA.x + 16, PUERTA.y + 10),
                                               (PUERTA.x + 16, PUERTA.bottom), (PUERTA.x + 3, PUERTA.bottom)])
    pygame.draw.circle(lienzo, (140, 120, 80), (PUERTA.x + 13, PUERTA.centery + 6), 1)


def crear_fijo() -> pygame.Surface:

    lienzo = atico_otro.crear_cuarto().copy()
    dibujar_puerta(lienzo)

    # UNA LUZ MORADA DETRAS DEL ANCIANO, PARA QUE SU SILUETA SE RECORTE EN LO OSCURO
    brillo(lienzo, (X_HOMBRE, Y_PISO - 110), 110, (170, 130, 200), 70)

    # CORALINE CON LA PIEDRA EN EL OJO
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    piedra.dibujar_piedra(lienzo, PIEDRA[0], PIEDRA[1], 2, 4, 0)
    pygame.draw.line(lienzo, personajes.CORALINE_COLORES["F"], (X_CORALINE + 8, Y_PISO - 52), (PIEDRA[0] - 2, PIEDRA[1] + 5), 2)

    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE VE POR LA PIEDRA
# --------------------------------------------------

def crear_vista_gris() -> pygame.Surface:

    """LA PUERTA DE CERCA, EN GRIS (ASI SE VE TODO POR LA PIEDRA)."""

    vista = pygame.Surface((RADIO_VISTA * 2, RADIO_VISTA * 2))
    vista.fill((96, 96, 100))
    pygame.draw.rect(vista, (40, 40, 44), (40, 4, 44, 80))
    pygame.draw.rect(vista, (140, 140, 144), (40, 4, 44, 80), 3)
    pygame.draw.rect(vista, (70, 70, 74), (0, 62, 80, 20))
    for y in range(64, 80, 5):
        pygame.draw.line(vista, (60, 60, 64), (0, y), (80, y))

    return vista


def dibujar_vista(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL CIRCULO DE LA PIEDRA: LA RATA GRANDE JUNTO A LA PUERTA Y LA CANICA QUE BRILLA COMO ESTRELLA."""

    if "vista" not in CAPAS:
        CAPAS["vista"] = crear_vista_gris()

    vista = CAPAS["vista"].copy()

    # LA RATA GRANDE (EN GRIS), QUIETA Y ATENTA, CON LA CANICA ENTRE LAS GARRAS
    capa = pygame.Surface(vista.get_size(), pygame.SRCALPHA)
    personajes.dibujar_rata_negra(capa, 30, 68, True, 0, 2)
    gris = pygame.transform.grayscale(capa)
    vista.blit(gris, (0, 0))

    canica = (54, 62)
    late = (math.sin(tiempo * 4) + 1) / 2
    brillo(vista, canica, 12 + int(late * 4), (255, 230, 150), 160)
    for k in range(4):
        angulo = k * math.pi / 2 + tiempo * 0.8
        largo = 5 + int(late * 3)
        pygame.draw.line(vista, (255, 246, 200), canica,
                         (canica[0] + int(math.cos(angulo) * largo), canica[1] + int(math.sin(angulo) * largo)))
    pygame.draw.circle(vista, (255, 252, 230), canica, 2)

    # RECORTE REDONDO CON ORILLA DE PIEDRA VERDE
    mascara = pygame.Surface(vista.get_size(), pygame.SRCALPHA)
    pygame.draw.circle(mascara, (255, 255, 255, 255), (RADIO_VISTA, RADIO_VISTA), RADIO_VISTA)
    redonda = vista.convert_alpha()
    redonda.blit(mascara, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)

    x, y = VISTA
    lienzo.blit(redonda, (x - RADIO_VISTA, y - RADIO_VISTA))
    pygame.draw.circle(lienzo, piedra.VETAS[1], VISTA, RADIO_VISTA + 3, 4)
    pygame.draw.circle(lienzo, piedra.VETAS[3], VISTA, RADIO_VISTA + 1, 1)
    pygame.draw.circle(lienzo, COLOR_CONTORNO, VISTA, RADIO_VISTA + 5, 1)

    # PUNTITOS QUE UNEN LA PIEDRA CON EL CIRCULO
    for k in range(1, 6):
        px = PIEDRA[0] + (VISTA[0] - RADIO_VISTA - PIEDRA[0]) * k // 6
        py = PIEDRA[1] + (VISTA[1] + 10 - PIEDRA[1]) * k // 6
        lienzo.set_at((px, py), piedra.VETAS[4])


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    atico_otro.dibujar_ojos_rojos(lienzo, tiempo, OJOS)
    dibujar_hombre(lienzo, tiempo)
    atico_otro.dibujar_neblina(lienzo, tiempo)
    dibujar_vista(lienzo, tiempo)

    mostrar(ventana, lienzo)
