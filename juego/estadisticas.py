"""Estadísticas de Coraline. Abren o bloquean opciones según su valor."""

# Valores con los que empieza una partida nueva.
ESTADISTICAS_INICIALES: dict = {
    "valentia": 0,
    "cordura": 10,
    "confianza_gato": 0,
}

# Rango de cada estadística (propuesta: confirmar entre los dos).
VALOR_MINIMO: int = 0
VALOR_MAXIMO: int = 10

# Limites para elegir el final (ver motor.elegir_final).
CORDURA_FINAL_PESADILLAS: int = 2   # cordura igual o menor: final agridulce
CORDURA_FINAL_BUENO: int = 8        # cordura igual o mayor...
GATO_FINAL_BUENO: int = 9           # ...y confianza del gato igual o mayor: final bueno
CORDURA_FINAL_FAMILIA: int = 6      # con el recuerdo mama_le_creyo: final de la familia


def cumple_requisito(estado: dict, nombre: str, minimo: int) -> bool:
    """True si la estadística `nombre` es mayor o igual a `minimo`."""
    if nombre not in estado["estadisticas"]:
        return False
    return estado["estadisticas"][nombre] >= minimo


def modificar(estado: dict, nombre: str, cantidad: int) -> None:
    """Suma `cantidad` (puede ser negativa) a la estadística,
    sin salirse de VALOR_MINIMO y VALOR_MAXIMO."""
    valor: int = estado["estadisticas"].get(nombre, 0) + cantidad
    if valor < VALOR_MINIMO:
        valor = VALOR_MINIMO
    if valor > VALOR_MAXIMO:
        valor = VALOR_MAXIMO
    estado["estadisticas"][nombre] = valor
