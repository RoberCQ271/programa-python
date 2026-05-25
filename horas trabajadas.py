# ==========================================
# Nombre del estudiante: Rober Cuastumal
# Grupo: 213022_482
# Programa: Ingeniería Industrial
# Código fuente: autoría propia
# Descripción: Horas trabajadas
# ==========================================

# Matriz con:
# [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

recursos = [
    ["Carlos", 8, 9, 8, 10, 9],
    ["Ana", 7, 8, 8, 8, 7],
    ["Luis", 9, 9, 10, 8, 9],
    ["Marta", 8, 8, 8, 8, 8]
]

import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')


def validar_recursos(lista_recursos):
    """Valida la estructura y los valores de la lista `recursos`.

    Lanza `ValueError` con un mensaje claro si hay problemas.
    """
    if not isinstance(lista_recursos, (list, tuple)):
        raise ValueError("Los recursos deben ser una lista o tupla de registros.")

    for idx, registro in enumerate(lista_recursos, start=1):
        if not isinstance(registro, (list, tuple)):
            raise ValueError(f"Registro #{idx} no es una lista/tupla: {registro}")
        if len(registro) < 2:
            raise ValueError(f"Registro #{idx} debe contener nombre y al menos una hora: {registro}")

        nombre = registro[0]
        horas = registro[1:]
        for h in horas:
            try:
                val = float(h)
            except (TypeError, ValueError):
                raise ValueError(f"Hora no numérica en registro '{nombre}': {h}")
            if val < 0:
                raise ValueError(f"Hora negativa en registro '{nombre}': {h}")


# Umbral de horas para considerar sobretiempo
UMBRAL_HORAS = 40


# Función para calcular horas y clasificación
def calcular_horas(datos_recurso):
    """Calcula total de horas, promedio y clasificación.

    Args:
        datos_recurso (list): [nombre, h1, h2, ...]

    Returns:
        tuple: (nombre, total_horas, promedio_diario, clasificacion)

    Raises:
        ValueError: si la fila no tiene el formato esperado o contiene valores no numéricos.
    """

    if not isinstance(datos_recurso, (list, tuple)) or len(datos_recurso) < 2:
        raise ValueError(f"Registro inválido: {datos_recurso}")

    nombre = datos_recurso[0]
    horas = datos_recurso[1:]

    try:
        horas_num = [float(h) for h in horas]
    except (TypeError, ValueError):
        raise ValueError(f"Horas no numéricas en registro de {nombre}: {horas}")

    total_horas = sum(horas_num)
    promedio = total_horas / len(horas_num) if horas_num else 0.0
    clasificacion = "Sobretiempo" if total_horas > UMBRAL_HORAS else "Horario Estándar"

    return nombre, total_horas, promedio, clasificacion


def mostrar_encabezado():
    print("CONTROL DE HORAS SEMANALES")
    print("-" * 50)
    print(f"{'Recurso':<12}{'Total':>8}{'Promedio':>12}{'Clasificación':>20}")
    print("-" * 50)


def mostrar_registro(nombre, total, promedio, clasificacion):
    print(f"{nombre:<12}{total:8.1f}{promedio:12.2f}{clasificacion:>20}")


if __name__ == "__main__":
    mostrar_encabezado()

    for recurso in recursos:
        try:
            nombre, total, promedio, clasificacion = calcular_horas(recurso)
        except ValueError as e:
            print(f"Error procesando registro: {e}")
            continue

        mostrar_registro(nombre, total, promedio, clasificacion)

    print("-" * 50)
    print("-" * 50)
