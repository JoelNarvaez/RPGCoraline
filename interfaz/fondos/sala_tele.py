"""FONDO DIBUJADO CON CODIGO: CORALINE FRENTE A LA TELE, EN LA SALA.

El salon de verdad (el de salon_puerta.py, verde azulado) en una tarde
nublada. Coraline esta parada frente a una tele vieja, con el control en la
mano, cambiando de canal. Atras hay un sofa y una ventana gris. Se usa en
cap01_r01. tele_mama.py usa las mismas partes con la tele apagada.

Lo que se mueve: la pantalla cambia de canal (colores y rayitas) y su luz
pinta a Coraline.
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mezclar, degradado, brillo, orillas_oscuras, mostrar
from interfaz.fondos import salon_puerta
from interfaz.fondos import personajes

Y_PISO = salon_puerta.Y_PISO

TELE = pygame.Rect(566, 206, 50, 40)           # mueble de la tele (sin la mesita)
PANTALLA = pygame.Rect(572, 212, 34, 28)
SOFA = pygame.Rect(404, 234, 110, Y_PISO - 234)
VENTANA = pygame.Rect(440, 70, 70, 92)
X_CORALINE = 530

# COLORES DE CADA CANAL: NOTICIAS, CONCURSO, PROGRAMA DE COCINA, ESTATICA
CANALES = [(70, 110, 190), (220, 120, 60), (230, 200, 120), (150, 150, 150)]

CAPAS = {}


# --------------------------------------------------
# PARTE FIJA
# --------------------------------------------------

def dibujar_ventana(lienzo: pygame.Surface) -> None:

    """VENTANA CON CIELO NUBLADO Y CORTINAS."""

    pygame.draw.rect(lienzo, (30, 64, 68), VENTANA.inflate(8, 8))
    degradado(lienzo, VENTANA, (150, 160, 170), (190, 196, 196), 5)

    # TECHOS DE LAS CASAS DE ENFRENTE
    for x, alto in [(0, 18), (24, 26), (50, 14)]:
        pygame.draw.rect(lienzo, (96, 100, 110), (VENTANA.x + x, VENTANA.bottom - alto, 22, alto))

    pygame.draw.line(lienzo, (30, 64, 68), VENTANA.midtop, VENTANA.midbottom, 2)
    pygame.draw.line(lienzo, (30, 64, 68), VENTANA.midleft, VENTANA.midright, 2)

    # CORTINAS A LOS LADOS
    for x in [VENTANA.x - 12, VENTANA.right - 2]:
        pygame.draw.rect(lienzo, (120, 70, 80), (x, VENTANA.y - 8, 14, VENTANA.height + 20))
        for k in range(3):
            pygame.draw.line(lienzo, (96, 52, 62), (x + 3 + k * 4, VENTANA.y - 6), (x + 3 + k * 4, VENTANA.bottom + 10))


def dibujar_sofa(lienzo: pygame.Surface) -> None:

    """SOFA DE DOS COJINES VISTO DE FRENTE."""

    capa = capa_vacia()
    tela = (122, 84, 70)
    sombra = mezclar(tela, (0, 0, 0), 0.3)

    pygame.draw.rect(capa, tela, (SOFA.x + 6, SOFA.y, SOFA.width - 12, 26), border_top_left_radius=8,
                     border_top_right_radius=8)
    pygame.draw.rect(capa, sombra, (SOFA.x, SOFA.y + 14, 14, 30), border_radius=5)
    pygame.draw.rect(capa, sombra, (SOFA.right - 14, SOFA.y + 14, 14, 30), border_radius=5)

    for k in range(2):
        cojin = pygame.Rect(SOFA.x + 14 + k * 41, SOFA.y + 24, 40, 14)
        pygame.draw.rect(capa, mezclar(tela, (255, 255, 255), 0.12), cojin, border_radius=4)
        pygame.draw.rect(capa, sombra, cojin, 1, border_radius=4)

    pygame.draw.rect(capa, sombra, (SOFA.x + 2, SOFA.y + 38, SOFA.width - 4, 6))

    for x in [SOFA.x + 6, SOFA.right - 9]:
        pygame.draw.rect(capa, (70, 48, 36), (x, Y_PISO - 9, 3, 9))

    pegar_con_contorno(lienzo, capa)


def dibujar_tele(lienzo: pygame.Surface) -> None:

    """TELE VIEJA DE CAJA CON ANTENA DE CONEJO, SOBRE UNA MESITA. LA PANTALLA VA APARTE."""

    capa = capa_vacia()

    # MESITA
    pygame.draw.rect(capa, (96, 66, 46), (TELE.x - 6, TELE.bottom, TELE.width + 12, 6))
    for x in [TELE.x - 3, TELE.right + 1]:
        pygame.draw.rect(capa, (76, 52, 38), (x, TELE.bottom + 6, 3, Y_PISO - TELE.bottom - 6))

    # CAJA DE LA TELE CON PERILLAS
    pygame.draw.rect(capa, (70, 62, 60), TELE, border_radius=4)
    pygame.draw.rect(capa, (16, 18, 22), PANTALLA.inflate(2, 2), border_radius=3)
    pygame.draw.circle(capa, (180, 170, 150), (TELE.right - 4, TELE.y + 10), 2)
    pygame.draw.circle(capa, (180, 170, 150), (TELE.right - 4, TELE.y + 18), 2)

    # ANTENA DE CONEJO
    pygame.draw.line(capa, (60, 60, 66), (TELE.centerx, TELE.y), (TELE.centerx - 14, TELE.y - 22))
    pygame.draw.line(capa, (60, 60, 66), (TELE.centerx, TELE.y), (TELE.centerx + 12, TELE.y - 24))
    pygame.draw.rect(capa, (50, 50, 56), (TELE.centerx - 4, TELE.y - 3, 8, 3))

    pegar_con_contorno(lienzo, capa)


def dibujar_sala(lienzo: pygame.Surface) -> None:

    """LA PARED, EL PISO, LA VENTANA, EL SOFA Y LA TELE (COMPARTIDO CON tele_mama.py)."""

    salon_puerta.dibujar_pared(lienzo)
    salon_puerta.dibujar_piso(lienzo)
    dibujar_ventana(lienzo)
    dibujar_sofa(lienzo)
    dibujar_tele(lienzo)

    brillo(lienzo, VENTANA.center, 90, (200, 210, 220), 45)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    dibujar_sala(lienzo)

    # CORALINE DE ESPALDAS A LA VENTANA, MIRANDO LA TELE
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 8, True)

    # EL CONTROL EN SU MANO
    pygame.draw.rect(lienzo, (30, 30, 36), (X_CORALINE + 12, Y_PISO - 46, 4, 8))
    lienzo.set_at((X_CORALINE + 13, Y_PISO - 45), (220, 60, 60))

    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_pantalla(lienzo: pygame.Surface, tiempo: float) -> None:

    """CADA 1.5 SEGUNDOS CAMBIA DE CANAL; ENTRE CANALES HAY UN INSTANTE DE ESTATICA."""

    canal = int(tiempo / 1.5) % len(CANALES)
    fase = tiempo % 1.5

    if fase < 0.15:

        # ESTATICA: PUNTITOS QUE CAMBIAN EN CADA VUELTA
        pygame.draw.rect(lienzo, (60, 60, 64), PANTALLA)

        for i in range(70):
            x = PANTALLA.x + (i * 13 + int(tiempo * 97)) % PANTALLA.width
            y = PANTALLA.y + (i * 7 + int(tiempo * 61)) % PANTALLA.height
            lienzo.set_at((x, y), (220, 220, 220))

        return

    color = CANALES[canal]
    degradado(lienzo, PANTALLA, mezclar(color, (255, 255, 255), 0.3), color, 4)

    # RAYITAS DE LA PANTALLA VIEJA Y UNA FIGURITA DEL PROGRAMA
    for y in range(PANTALLA.y + 1, PANTALLA.bottom, 3):
        pygame.draw.line(lienzo, mezclar(color, (0, 0, 0), 0.2), (PANTALLA.x, y), (PANTALLA.right - 1, y))

    pygame.draw.circle(lienzo, mezclar(color, (0, 0, 0), 0.5), (PANTALLA.centerx - 4, PANTALLA.y + 11), 4)
    pygame.draw.rect(lienzo, mezclar(color, (0, 0, 0), 0.5), (PANTALLA.centerx - 9, PANTALLA.y + 16, 10, 12))

    lienzo.blit(luz_de_canal(canal), (PANTALLA.centerx - 60, PANTALLA.centery - 60))


def luz_de_canal(canal: int) -> pygame.Surface:

    """LA LUZ DE LA PANTALLA CON EL COLOR DEL CANAL (SE CALCULA UNA VEZ POR CANAL)."""

    clave = "luz" + str(canal)

    if clave not in CAPAS:
        CAPAS[clave] = pygame.Surface((120, 120), pygame.SRCALPHA)
        brillo(CAPAS[clave], (60, 60), 60, CANALES[canal], 50)

    return CAPAS[clave]


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_pantalla(lienzo, tiempo)

    mostrar(ventana, lienzo)
