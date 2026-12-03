# ==============================================================================
# Nombre del estudiante: Yan Daruin Rodríguez Trillos
# Curso: Fundamentos de Programación (213022A_2204)
# Programa: Ingeniería de Sistemas - ECBTI - UNAD
# Actividad: Fase 5 - Evaluación Final POA
# ==============================================================================

TASA_RETENCION = 0.10
BONO_DESEMPENO = 250000.0
UMBRAL_CUMPLIMIENTO = 85.0


def calcular_salario_bruto(horas_trabajadas: float, tarifa_hora: float) -> float:
    """Calcula el salario bruto a partir de las horas trabajadas y la tarifa por hora."""
    return horas_trabajadas * tarifa_hora


def calcular_bonificacion(indice_cumplimiento: float) -> float:
    """Asigna una bonificación fija si el índice de cumplimiento supera el umbral establecido."""
    if indice_cumplimiento >= UMBRAL_CUMPLIMIENTO:
        return BONO_DESEMPENO
    return 0.0


def calcular_salario_neto(
    salario_bruto: float, bonificacion: float, tasa_retencion: float = TASA_RETENCION
) -> tuple[float, float]:
    """Calcula el valor descontado por retención y el salario neto final."""
    total_ingresos = salario_bruto + bonificacion
    descuento = total_ingresos * tasa_retencion
    salario_neto = total_ingresos - descuento
    return descuento, salario_neto


def procesar_registro_colaborador(colaborador: dict) -> dict | None:
    """Valida y procesa los datos de un colaborador, retornando un diccionario con los cálculos."""
    try:
        nombre = str(colaborador["nombre"]).strip()
        horas = float(colaborador["horas"])
        tarifa = float(colaborador["tarifa"])
        cumplimiento = float(colaborador["cumplimiento"])

        if not nombre:
            raise ValueError("El nombre del colaborador no puede estar vacío.")
        if horas < 0 or tarifa <= 0:
            raise ValueError("Las horas no pueden ser negativas y la tarifa debe ser mayor que cero.")
        if not (0.0 <= cumplimiento <= 100.0):
            raise ValueError("El cumplimiento debe estar en el rango de 0 a 100.")

        bruto = calcular_salario_bruto(horas, tarifa)
        bono = calcular_bonificacion(cumplimiento)
        descuento, neto = calcular_salario_neto(bruto, bono)

        return {
            "nombre": nombre,
            "horas": horas,
            "tarifa": tarifa,
            "cumplimiento": cumplimiento,
            "bruto": bruto,
            "bono": bono,
            "descuento": descuento,
            "neto": neto,
        }
    except KeyError as e:
        print(f"[ERROR DE ESTRUCTURA] Falta la clave obligatoria {e} en el registro.")
        return None
    except (ValueError, TypeError) as e:
        print(
            f"[ERROR DE VALIDACIÓN] Datos inválidos ({e}) en registro: "
            f"{colaborador.get('nombre', 'Sin nombre')}."
        )
        return None


def generar_reporte_final(lista_colaboradores: list[dict]) -> None:
    """Ejecuta el ciclo sobre todos los colaboradores, imprime el reporte y consolida totales."""
    print("=" * 88)
    print("      REPORTE CONSOLIDADO - EVALUACIÓN FINAL POA (FUNDAMENTOS DE PROGRAMACIÓN)      ")
    print("=" * 88)
    print(f"{'Colaborador':<18} | {'Horas':>6} | {'Cump.%':>6} | {'Bruto':>11} | {'Bono':>10} | {'Neto':>12}")
    print("-" * 88)

    total_bruto = 0.0
    total_bonos = 0.0
    total_neto = 0.0
    procesados = 0

    for item in lista_colaboradores:
        resultado = procesar_registro_colaborador(item)
        if resultado is not None:
            procesados += 1
            total_bruto += resultado["bruto"]
            total_bonos += resultado["bono"]
            total_neto += resultado["neto"]
            print(
                f"{resultado['nombre']:<18} | "
                f"{resultado['horas']:>6.1f} | "
                f"{resultado['cumplimiento']:>6.1f} | "
                f"${resultado['bruto']:>10,.2f} | "
                f"${resultado['bono']:>9,.2f} | "
                f"${resultado['neto']:>11,.2f}"
            )

    print("-" * 88)
    print(f"Registros válidos procesados: {procesados} de {len(lista_colaboradores)}")
    print(f"Total Salarios Brutos: ${total_bruto:,.2f}")
    print(f"Total Bonificaciones:  ${total_bonos:,.2f}")
    print(f"Total Salarios Netos:  ${total_neto:,.2f}")
    print("=" * 88)


def main() -> None:
    """Función principal que define los datos de prueba y ejecuta el sistema."""
    datos_evaluacion = [
        {"nombre": "Ana García", "horas": 160, "tarifa": 25000, "cumplimiento": 92.0},
        {"nombre": "Luis Pérez", "horas": "150", "tarifa": 28000, "cumplimiento": 85.0},
        {"nombre": "Marta López", "horas": 165, "tarifa": 22000, "cumplimiento": 78.5},
        {"nombre": "Carlos Ruiz", "horas": 140, "tarifa": 30000, "cumplimiento": 96.0},
        {"nombre": "Registro Inválido", "horas": -10, "tarifa": 20000, "cumplimiento": 80.0},
    ]
    generar_reporte_final(datos_evaluacion)


if __name__ == "__main__":
    main()
