
# Problema 5: Registro de horas trabajadas
# Fase 5 - Evaluación Final POA
# Estudiante: Medardo Enrique Barranco Almanza

# Matriz de datos de los recursos
recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 9, 8, 8],
    ["Maria", 7, 8, 8, 7, 8],
    ["Jose", 10, 9, 9, 9, 8]
]

# Funcion para calcular y clasificar las horas
def calcular_jornada(recurso):
    total_horas = sum(recurso[1:6])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


# Mostrar informe de resultados
print("======================================")
print(" INFORME DE HORAS SEMANALES")
print("======================================")

for recurso in recursos:
    total, clasificacion = calcular_jornada(recurso)

    print("Recurso:", recurso[0])
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print("--------------------------------------")
