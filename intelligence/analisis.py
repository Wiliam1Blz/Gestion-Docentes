"""Funciones de análisis descriptivo para Gestión Docente.

No toma decisiones sobre personas ni predice sanciones, contratación o desempeño.
Trabaja únicamente con los datos agregados o anonimizados que reciba.
"""
from statistics import mean


def analizar(payload):
    valores = payload.get("evaluaciones", [])
    if not isinstance(valores, list):
        raise ValueError("evaluaciones debe ser una lista")
    notas = []
    for valor in valores:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise ValueError("Cada evaluación debe ser numérica")
        if not 0 <= valor <= 20:
            raise ValueError("Las evaluaciones deben estar entre 0 y 20")
        notas.append(float(valor))

    asistencia = payload.get("asistencias", [])
    if not isinstance(asistencia, list):
        raise ValueError("asistencias debe ser una lista")
    asistencias = []
    for valor in asistencia:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)) or not 0 <= valor <= 100:
            raise ValueError("Las asistencias deben ser números entre 0 y 100")
        asistencias.append(float(valor))

    resultado = {
        "cantidad_evaluaciones": len(notas),
        "promedio_evaluaciones": round(mean(notas), 2) if notas else None,
        "nota_minima": min(notas) if notas else None,
        "nota_maxima": max(notas) if notas else None,
        "cantidad_asistencias": len(asistencias),
        "promedio_asistencia": round(mean(asistencias), 2) if asistencias else None,
        "observaciones": [],
        "alcance": "Análisis descriptivo; no constituye una decisión ni evaluación automática de personas.",
    }
    if notas and mean(notas) < 13:
        resultado["observaciones"].append("El promedio agregado está por debajo de la referencia de 13; revisar los cursos y ofrecer acompañamiento.")
    if asistencias and mean(asistencias) < 80:
        resultado["observaciones"].append("La asistencia agregada está por debajo de la referencia de 80%; revisar horarios, registros y barreras de participación.")
    if not notas and not asistencias:
        resultado["observaciones"].append("No hay datos suficientes para generar un resumen.")
    return resultado
