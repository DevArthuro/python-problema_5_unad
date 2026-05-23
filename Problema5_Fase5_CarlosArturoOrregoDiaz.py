# Problema 5 - Fase 5
# Autor: Carlos Arturo Orrego Diaz
# Descripcion: Calcula el total de horas semanales por
# recurso y clasifica la jornada como "Sobretiempo" u
# "Horario Estandar" segun un umbral de 40 horas.

# Constante con el umbral de horas estandar
UMBRAL = 40

# Lista de nombres de los recursos (4 personas)
nombres = ["Ana", "Luis", "Pedro", "Maria"]

# Matriz de horas trabajadas: 4 recursos x 5 dias (Lun-Vie)
horas = [
    [8, 8, 8, 8, 8],      # Ana
    [10, 9, 10, 9, 8],    # Luis
    [7, 8, 7, 6, 8],      # Pedro
    [9, 9, 9, 9, 9]       # Maria
]

# Funcion que calcula el total de horas
# semanales de un recurso y clasifica su jornada.
def calcular_y_clasificar(lista_horas):
    # Sumar las horas del recurso
    total = 0
    for h in lista_horas:
        total = total + h

    # Clasificar la jornada segun el umbral
    if total > UMBRAL:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estandar"

    return total, clasificacion



# Programa principal: recorrer la matriz e imprimir
# el resultado de cada recurso en formato de tabla.
print("-------------------------------------------------------------")
print("            REPORTE SEMANAL DE HORAS TRABAJADAS              ")
print("-------------------------------------------------------------")
print("Recurso\tLun\tMar\tMie\tJue\tVie\tTotal\tJornada")
print("-------------------------------------------------------------")

for i in range(len(nombres)):
    nombre = nombres[i]
    horas_recurso = horas[i]
    total, clasificacion = calcular_y_clasificar(horas_recurso)
    print(nombre + "\t" +
          str(horas_recurso[0]) + "\t" +
          str(horas_recurso[1]) + "\t" +
          str(horas_recurso[2]) + "\t" +
          str(horas_recurso[3]) + "\t" +
          str(horas_recurso[4]) + "\t" +
          str(total) + "\t" +
          clasificacion)

mensaje_final = "Umbral de horas estandar: 40 horas semanales"

print("-" * len(mensaje_final))
print(mensaje_final)
print("-" * len(mensaje_final))