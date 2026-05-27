# Universidad Nacional Abierta y a Distancia (UNAD)
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA - Problema 5

def calcular_y_clasificar_jornada(fila_recurso):
    nombre = fila_recurso[0]
    total_horas = sum(fila_recurso[1:])
    
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
        
    return nombre, total_horas, clasificacion


def generar_informe_horas():
    print("==================================================")
    print("      INFORME DE JORNADAS LABORALES - SEMANAL     ")
    print("==================================================\n")
    
    matriz_recursos = [
        ["Juan Pérez", 8, 8, 9, 8, 8],
        ["María López", 8, 7, 8, 8, 8],
        ["Carlos Gómez", 9, 9, 10, 8, 9],
        ["Ana Rodríguez", 8, 8, 8, 8, 8]
    ]
    
    for recurso in matriz_recursos:
        nombre, total_horas, jornada = calcular_y_clasificar_jornada(recurso)
        
        print(f"Recurso: {nombre}")
        print(f"  - Total Horas Semanales: {total_horas} hrs")
        print(f"  - Clasificación Jornada: {jornada}")
        print("-" * 50)

if __name__ == "__main__":
    generar_informe_horas()
    print("\nPresiona Enter para salir...")
    input()