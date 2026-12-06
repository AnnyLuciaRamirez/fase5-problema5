# Fase 5 - Evaluacion Final POA
# Nombre: Anny Lucia Ramirez Rodriguez
# Curso: Fundamentos de Programacion - Codigo 213022_1164
# Problema 5: Calculo de horas semanales y clasificacion de jornadas laborales


# Matriz con cuatro recursos y sus horas de lunes a viernes.
matriz = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 9, 8, 9, 8],
    ["Maria", 7, 7, 8, 7, 7],
    ["Carlos", 8, 8, 8, 9, 8]
]


# Funcion para calcular y clasificar las horas.
def calcular_jornada(recurso):
    total_horas = 0

    # Se recorren las cinco posiciones de las horas.
    for posicion in range(1, 6):
        total_horas = total_horas + recurso[posicion]

    # Clasificacion de la jornada.
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


# Recorrido de los cuatro recursos.
print("RESULTADO DE HORAS SEMANALES")
print("----------------------------")

for recurso in matriz:
    total, jornada = calcular_jornada(recurso)

    print("Recurso:", recurso[0])
    print("Total de horas:", total)
    print("Clasificacion:", jornada)
    print("----------------------------")