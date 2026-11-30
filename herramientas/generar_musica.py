"""Genera la música del juego (recursos/sonidos/*.wav) con código: es música original."""

import array
import math
import os
import random
import wave

import config

MUESTRAS_POR_SEGUNDO: int = 22050
TAMANO_TABLA: int = 4096
TABLA_SENO: list = [math.sin(2 * math.pi * i / TAMANO_TABLA) for i in range(TAMANO_TABLA)]


def frecuencia(nota: float) -> float:
    """Nota MIDI (60 = Do central) a hertz."""
    return 440.0 * 2 ** ((nota - 69) / 12)


# INSTRUMENTOS

def seno(fase: float) -> float:
    return TABLA_SENO[int(fase * TAMANO_TABLA) % TAMANO_TABLA]


def triangulo(fase: float) -> float:
    f: float = fase % 1
    return 4 * f - 1 if f < 0.5 else 3 - 4 * f


def cuadrada(fase: float, ancho: float) -> float:
    return 1.0 if fase % 1 < ancho else -1.0


def muestra(instrumento: str, f: float, t: float, duracion: float) -> float:
    """Una muestra del instrumento en el segundo t de la nota (ya con su envolvente)."""
    fase: float = f * t
    if instrumento == "caja":
        # CAJA DE MUSICA: CAMPANITA QUE SE APAGA SOLA
        onda: float = seno(fase) + 0.35 * seno(fase * 2) + 0.12 * seno(fase * 3.01)
        return onda * math.exp(-t / 0.55) * min(1.0, t / 0.003)
    elif instrumento == "piano":
        onda = seno(fase) + 0.4 * seno(fase * 2) + 0.15 * seno(fase * 3) + 0.05 * seno(fase * 4)
        return onda * math.exp(-t / 0.9) * min(1.0, t / 0.005)
    elif instrumento == "pulso":
        onda = cuadrada(fase, 0.25) * 0.5
        return onda * envolvente_sostenida(t, duracion, 0.01, 0.08) * (0.8 + 0.2 * math.exp(-t / 0.2))
    elif instrumento == "bajo":
        return triangulo(fase) * envolvente_sostenida(t, duracion, 0.01, 0.06)
    elif instrumento == "pad":
        onda = seno(fase * 0.996) + seno(fase) + seno(fase * 1.004) + 0.3 * seno(fase * 2.002)
        return onda * 0.3 * envolvente_sostenida(t, duracion, 0.5, 0.6)
    elif instrumento == "pad_raro":
        onda = seno(fase * 0.985) + seno(fase) + seno(fase * 1.017)
        return onda * 0.3 * envolvente_sostenida(t, duracion, 0.4, 0.6) * (1 + 0.3 * seno(t * 5))
    elif instrumento == "bombo":
        golpe: float = 45 + 90 * math.exp(-t / 0.03)
        return seno(golpe * t) * math.exp(-t / 0.18)
    elif instrumento == "tarola":
        return (random.random() * 2 - 1) * math.exp(-t / 0.09) * 0.6 + seno(190 * t) * math.exp(-t / 0.05) * 0.4
    elif instrumento == "platillo":
        return (random.random() * 2 - 1) * math.exp(-t / 0.03) * 0.5
    elif instrumento == "tic":
        return seno(f * t) * math.exp(-t / 0.015)
    return 0.0


def envolvente_sostenida(t: float, duracion: float, ataque: float, salida: float) -> float:
    """Sube en `ataque` segundos, se mantiene mientras dura la nota y se apaga en `salida`."""
    if t < ataque:
        return t / ataque
    if t < duracion:
        return 1.0
    return max(0.0, 1 - (t - duracion) / salida)


COLA: dict = {"caja": 2.5, "piano": 3.5, "pulso": 0.08, "bajo": 0.06, "pad": 0.6, "pad_raro": 0.6,
              "bombo": 0.6, "tarola": 0.4, "platillo": 0.15, "tic": 0.08}


# MEZCLA

def mezclar(notas: list, pulsos_por_minuto: float, total_pulsos: int, eco: float, suave: float) -> list:
    """Suma todas las notas en una lista de muestras que da la vuelta (para repetirse sin corte)."""
    segundos_por_pulso: float = 60 / pulsos_por_minuto
    largo: int = int(total_pulsos * segundos_por_pulso * MUESTRAS_POR_SEGUNDO)
    mezcla: list = [0.0] * largo
    for inicio, pulsos, nota, instrumento, volumen in notas:
        duracion: float = pulsos * segundos_por_pulso
        f: float = frecuencia(nota)
        primera: int = int(inicio * segundos_por_pulso * MUESTRAS_POR_SEGUNDO)
        cuantas: int = int((duracion + COLA[instrumento]) * MUESTRAS_POR_SEGUNDO)
        for i in range(cuantas):
            t: float = i / MUESTRAS_POR_SEGUNDO
            mezcla[(primera + i) % largo] += muestra(instrumento, f, t, duracion) * volumen

    # ECO: SE REPITE MAS BAJITO 3/8 DE SEGUNDO DESPUES
    retraso: int = int(0.375 * MUESTRAS_POR_SEGUNDO)
    original: list = list(mezcla)
    for i in range(largo):
        mezcla[i] += original[(i - retraso) % largo] * eco + original[(i - 2 * retraso) % largo] * eco * eco

    # FILTRO QUE QUITA LO CHILLON (MAS ALTO = MAS SUAVE)
    for vuelta in range(2):
        salida: float = 0.0
        for i in range(largo):
            salida = salida + (mezcla[i] - salida) * (1 - suave)
        for i in range(largo):
            salida = salida + (mezcla[i] - salida) * (1 - suave)
            mezcla[i] = salida

    # SE QUITA EL PROMEDIO (LA ONDA CUADRADA LO MUEVE) PARA QUE QUEDE CENTRADA EN CERO
    promedio: float = sum(mezcla) / largo
    for i in range(largo):
        mezcla[i] = mezcla[i] - promedio
    return mezcla


def guardar(nombre: str, mezcla: list, volumen: float) -> None:
    pico: float = max(abs(x) for x in mezcla) or 1.0
    datos = array.array("h", [int(x / pico * 32767 * volumen) for x in mezcla])
    os.makedirs(config.RUTA_SONIDOS, exist_ok=True)
    ruta: str = os.path.join(config.RUTA_SONIDOS, nombre + ".wav")
    with wave.open(ruta, "wb") as archivo:
        archivo.setnchannels(1)
        archivo.setsampwidth(2)
        archivo.setframerate(MUESTRAS_POR_SEGUNDO)
        archivo.writeframes(datos.tobytes())
    print("  " + ruta + "  (" + str(round(len(mezcla) / MUESTRAS_POR_SEGUNDO, 1)) + " s)")


# ACORDES Y ACOMPANAMIENTOS

ACORDES: dict = {
    "Am": [57, 60, 64], "F": [53, 57, 60], "C": [48, 52, 55], "E": [52, 56, 59], "Dm": [50, 53, 57],
    "G": [55, 59, 62], "Em": [52, 55, 59], "D": [50, 54, 57], "Bb": [46, 50, 53], "Gm": [55, 58, 62],
    "A": [57, 61, 64], "Cmaj7": [48, 52, 55, 59], "Am7": [57, 60, 64, 67], "Dm7": [50, 53, 57, 60],
    "G7": [55, 59, 62, 65], "Caug": [48, 52, 56], "Fm": [53, 56, 60], "Ab": [56, 60, 63], "Eaug": [52, 56, 60],
}


def pad(progresion: list, pulsos_por_acorde: int, volumen: float, instrumento: str = "pad") -> list:
    notas: list = []
    for i, acorde in enumerate(progresion):
        for nota in ACORDES[acorde]:
            notas.append((i * pulsos_por_acorde, pulsos_por_acorde, nota + 12, instrumento, volumen))
    return notas


def melodia(compases: list, pulsos_por_compas: int, instrumento: str, volumen: float) -> list:
    """compases: una lista por compás de (pulso, duración, nota)."""
    notas: list = []
    for i, compas in enumerate(compases):
        for pulso, duracion, nota in compas:
            notas.append((i * pulsos_por_compas + pulso, duracion, nota, instrumento, volumen))
    return notas


# LAS PISTAS

def pista_menu() -> None:
    progresion: list = ["Am", "F", "C", "E", "Am", "F", "Dm", "E", "F", "G", "C", "Am", "Dm", "E", "Am", "Am"]
    notas: list = pad(progresion, 3, 0.10)
    for i, acorde in enumerate(progresion):
        tonos: list = ACORDES[acorde]
        notas.append((i * 3, 1, tonos[0] - 12, "piano", 0.35))
        notas.append((i * 3 + 1, 1, tonos[1], "caja", 0.12))
        notas.append((i * 3 + 2, 1, tonos[2], "caja", 0.12))
    notas += melodia([
        [(0, 1, 76), (1, 1, 72), (2, 1, 74)], [(0, 2, 72), (2, 1, 69)], [(0, 1, 67), (1, 1, 72), (2, 1, 76)],
        [(0, 1, 71), (1, 1, 68), (2, 1, 71)], [(0, 1, 76), (1, 1, 81), (2, 1, 76)], [(0, 1, 77), (1, 1, 76), (2, 1, 72)],
        [(0, 1, 74), (1, 1, 77), (2, 1, 81)], [(0, 3, 80)], [(0, 1, 81), (1, 1, 77), (2, 1, 72)],
        [(0, 1, 79), (1, 1, 74), (2, 1, 71)], [(0, 1, 76), (1, 1, 72), (2, 1, 67)], [(0, 2, 69), (2, 1, 72)],
        [(0, 1, 74), (1, 1, 72), (2, 1, 69)], [(0, 1, 68), (1, 1, 71), (2, 1, 74)], [(0, 3, 69)], [(0, 2, 64), (2, 1, 68)],
    ], 3, "caja", 0.45)
    guardar("menu", mezclar(notas, 84, 48, 0.28, 0.35), 0.8)


def pista_aburrido() -> None:
    progresion: list = ["Cmaj7", "Am7", "Dm7", "G7"] * 3
    notas: list = pad(progresion, 4, 0.07)
    for i, acorde in enumerate(progresion):
        tonos: list = ACORDES[acorde]
        notas.append((i * 4, 2, tonos[0] - 12, "bajo", 0.35))
        notas.append((i * 4 + 2, 2, tonos[2] - 12, "bajo", 0.25))
        notas.append((i * 4 + 1, 1, tonos[1] + 12, "piano", 0.18))
        notas.append((i * 4 + 3, 1, tonos[3] + 12, "piano", 0.15))
        # EL RELOJ: TIC (AGUDO) Y TAC (MAS GRAVE)
        for pulso in range(4):
            notas.append((i * 4 + pulso, 0.1, 96 if pulso % 2 == 0 else 91, "tic", 0.12))
    notas += melodia([
        [(0, 3, 76)], [(0, 1, 72), (1, 2, 74)], [(0, 4, 77)], [(0, 2, 74), (2, 2, 71)],
        [(0, 3, 72)], [(1, 1, 76), (2, 2, 79)], [(0, 2, 77), (2, 2, 74)], [(0, 4, 71)],
        [(0, 2, 72), (2, 2, 76)], [(0, 4, 72)], [(0, 1, 74), (1, 1, 72), (2, 2, 69)], [(0, 4, 67)],
    ], 4, "piano", 0.35)
    guardar("aburrido", mezclar(notas, 70, 48, 0.22, 0.45), 0.75)


def pista_alegria() -> None:
    progresion: list = ["G", "D", "Em", "C"] * 4
    notas: list = []
    for i, acorde in enumerate(progresion):
        raiz: int = ACORDES[acorde][0] - 12
        for medio in range(8):
            notas.append((i * 4 + medio * 0.5, 0.4, raiz + (12 if medio % 2 == 1 else 0), "bajo", 0.3))
        for pulso in range(4):
            notas.append((i * 4 + pulso, 0.2, 36, "bombo" if pulso % 2 == 0 else "tarola", 0.45))
            notas.append((i * 4 + pulso + 0.5, 0.1, 90, "platillo", 0.2))
        for pulso in [1, 2.5, 3]:
            for nota in ACORDES[acorde]:
                notas.append((i * 4 + pulso, 0.3, nota + 12, "pulso", 0.06))
    frase_a: list = [[(0, 0.5, 79), (0.5, 0.5, 81), (1, 1, 83), (2, 1, 86), (3, 1, 83)],
                     [(0, 1.5, 81), (1.5, 0.5, 78), (2, 2, 74)],
                     [(0, 0.5, 76), (0.5, 0.5, 78), (1, 1, 79), (2, 1, 83), (3, 1, 79)],
                     [(0, 1, 76), (1, 1, 74), (2, 2, 72)]]
    frase_b: list = [[(0, 1, 83), (1, 0.5, 86), (1.5, 0.5, 88), (2, 2, 91)],
                     [(0, 1, 90), (1, 1, 86), (2, 2, 81)],
                     [(0, 1, 83), (1, 1, 79), (2, 1, 76), (3, 1, 79)],
                     [(0, 2, 81), (2, 2, 79)]]
    notas += melodia(frase_a + frase_b + frase_a + frase_b, 4, "pulso", 0.32)
    guardar("alegria", mezclar(notas, 120, 64, 0.15, 0.3), 0.75)


def pista_misterio() -> None:
    progresion: list = ["Dm", "Bb", "Gm", "A"] * 3
    notas: list = pad(progresion, 4, 0.09)
    for i, acorde in enumerate(progresion):
        tonos: list = ACORDES[acorde]
        notas.append((i * 4, 4, tonos[0] - 12, "bajo", 0.3))
        arpegio: list = [tonos[0] + 12, tonos[1] + 12, tonos[2] + 12, tonos[1] + 24]
        for medio in range(8):
            notas.append((i * 4 + medio * 0.5, 0.5, arpegio[medio % 4], "caja", 0.16))
    random.seed(3)
    for compas in [1, 3, 5, 7, 9, 11]:
        notas.append((compas * 4 + 2.5, 1, random.choice([86, 89, 93]), "caja", 0.2))
    guardar("misterio", mezclar(notas, 76, 48, 0.3, 0.4), 0.75)


def pista_suspenso() -> None:
    notas: list = []
    # ZUMBIDO GRAVE QUE CAMBIA MUY POCO
    for i, nota in enumerate([40, 40, 41, 40, 40, 39, 40, 41]):
        notas.append((i * 4, 4, nota, "pad_raro", 0.35))
        notas.append((i * 4, 4, nota + 7, "pad_raro", 0.12))
    # LATIDO: PUM-PUM
    for pulso in range(32):
        notas.append((pulso, 0.2, 30, "bombo", 0.55))
        notas.append((pulso + 0.28, 0.2, 30, "bombo", 0.35))
    # NOTAS AGUDAS QUE CHOCAN, DE VEZ EN CUANDO
    for pulso, nota in [(3, 88), (3.5, 89), (11, 83), (11.5, 84), (19, 88), (19.5, 89), (26, 91), (26.5, 92), (29, 76)]:
        notas.append((pulso, 1.5, nota, "caja", 0.18))
    guardar("suspenso", mezclar(notas, 60, 32, 0.32, 0.5), 0.8)


def pista_peligro() -> None:
    notas: list = []
    figura: list = [40, 40, 43, 40, 45, 40, 43, 42]
    for compas in range(8):
        subir: int = 0 if compas < 4 else 2 if compas < 6 else 3
        for medio in range(8):
            notas.append((compas * 4 + medio * 0.5, 0.4, figura[medio] + subir, "bajo", 0.4))
        for pulso in range(4):
            notas.append((compas * 4 + pulso, 0.2, 36, "bombo", 0.5))
            notas.append((compas * 4 + pulso + 0.5, 0.2, 36, "tarola" if pulso % 2 == 1 else "platillo", 0.35))
        for pulso, nota in [(0, 64), (1.5, 67), (3, 71)]:
            notas.append((compas * 4 + pulso, 0.4, nota + subir, "pulso", 0.22))
    guardar("peligro", mezclar(notas, 150, 32, 0.12, 0.3), 0.75)


def pista_triste() -> None:
    progresion: list = ["Am", "Em", "F", "E", "Am", "Dm", "F", "E"]
    notas: list = pad(progresion, 4, 0.08)
    for i, acorde in enumerate(progresion):
        tonos: list = ACORDES[acorde]
        notas.append((i * 4, 4, tonos[0] - 12, "piano", 0.3))
        notas.append((i * 4 + 2, 2, tonos[2], "piano", 0.12))
    notas += melodia([
        [(0, 2, 72), (2, 2, 71)], [(0, 3, 67), (3, 1, 71)], [(0, 2, 69), (2, 1, 72), (3, 1, 74)], [(0, 4, 71)],
        [(0, 2, 76), (2, 2, 72)], [(0, 2, 74), (2, 2, 77)], [(0, 2, 76), (2, 1, 72), (3, 1, 69)], [(0, 4, 68)],
    ], 4, "piano", 0.38)
    guardar("triste", mezclar(notas, 64, 32, 0.3, 0.5), 0.75)


def pista_otro_mundo() -> None:
    progresion: list = ["C", "Caug", "Am", "Ab", "Fm", "C", "Eaug", "G"] * 2
    notas: list = pad(progresion, 3, 0.08, "pad_raro")
    for i, acorde in enumerate(progresion):
        tonos: list = ACORDES[acorde]
        notas.append((i * 3, 1, tonos[0] - 12, "bajo", 0.3))
        notas.append((i * 3 + 1, 0.5, tonos[1] + 12, "caja", 0.12))
        notas.append((i * 3 + 2, 0.5, tonos[2] + 12, "caja", 0.12))
    tema: list = [
        [(0, 1, 79), (1, 1, 76), (2, 1, 72)], [(0, 1, 80), (1, 1, 76), (2, 1, 72)], [(0, 2, 76), (2, 1, 72)],
        [(0, 1, 75), (1, 1, 72), (2, 1, 68)], [(0, 1, 77), (1, 1, 72), (2, 1, 68)], [(0, 3, 67)],
        [(0, 1, 80), (1, 1, 76), (2, 1, 72)], [(0, 1, 74), (1, 1, 71), (2, 1, 67)],
    ]
    notas += melodia(tema, 3, "caja", 0.42)
    # LA SEGUNDA VUELTA LA TOCA EL PIANO UNA OCTAVA ABAJO, PARA QUE NO SE OIGA IGUAL
    for inicio, pulsos, nota, instrumento, volumen in melodia(tema, 3, "piano", 0.34):
        notas.append((inicio + 24, pulsos, nota - 12, instrumento, volumen))
    guardar("otro_mundo", mezclar(notas, 96, 48, 0.3, 0.35), 0.75)


def pista_inquietud() -> None:
    """La canción de cuna del menú que se rompe: más lenta, desafinada, con notas que caen
    medio tono y un latido por debajo."""
    progresion: list = ["Am", "F", "C", "E", "Am", "F", "Dm", "E"]
    notas: list = pad(progresion, 3, 0.12, "pad_raro")
    for i, acorde in enumerate(progresion):
        notas.append((i * 3, 3, ACORDES[acorde][0] - 24, "pad_raro", 0.3))
        notas.append((i * 3, 0.2, 30, "bombo", 0.45))
        notas.append((i * 3 + 0.3, 0.2, 30, "bombo", 0.3))
    random.seed(5)
    tema: list = [
        [(0, 1, 76), (1, 1, 72), (2, 1, 74)], [(0, 2, 72), (2, 1, 69)], [(0, 1, 67), (1, 1, 72), (2, 1, 76)],
        [(0, 1, 71), (1, 1, 68), (2, 1, 71)], [(0, 1, 76), (1, 1, 81), (2, 1, 76)], [(0, 1, 77), (1, 1, 76), (2, 1, 72)],
        [(0, 1, 74), (1, 1, 77), (2, 1, 81)], [(0, 3, 80)],
    ]
    for inicio, pulsos, nota, instrumento, volumen in melodia(tema, 3, "caja", 0.42):
        desafinada: float = nota + random.uniform(-0.35, 0.35)
        if random.random() < 0.25:
            desafinada = desafinada - 1   # una nota que cae medio tono: suena "mal"
        notas.append((inicio, pulsos, desafinada, instrumento, volumen))
    guardar("inquietud", mezclar(notas, 66, 24, 0.35, 0.45), 0.75)


def efecto_decision_mala() -> None:
    notas: list = [(0, 0.3, 28, "bombo", 0.9), (0.05, 1.6, 40, "pad_raro", 0.5), (0.05, 1.6, 41, "pad_raro", 0.4),
                   (0.1, 1.0, 76, "caja", 0.35), (0.1, 1.0, 77, "caja", 0.35), (0.5, 1.0, 70, "caja", 0.3)]
    guardar("decision_mala", mezclar(notas, 60, 4, 0.0, 0.35), 0.8)


def efecto_decision_buena() -> None:
    notas: list = [(0, 0.5, 84, "caja", 0.5), (0.18, 0.8, 91, "caja", 0.5), (0.18, 0.8, 88, "caja", 0.25)]
    guardar("decision_buena", mezclar(notas, 60, 4, 0.1, 0.2), 0.6)


def main() -> None:
    random.seed(1)
    print("Generando música en " + config.RUTA_SONIDOS)
    pista_menu()
    pista_aburrido()
    pista_alegria()
    pista_misterio()
    pista_suspenso()
    pista_peligro()
    pista_triste()
    pista_otro_mundo()
    pista_inquietud()
    efecto_decision_mala()
    efecto_decision_buena()


if __name__ == "__main__":
    main()
