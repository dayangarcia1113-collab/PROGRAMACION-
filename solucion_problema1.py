# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Solución al Problema 1: Compromiso de Sesiones de Clientes

def clasificar_compromiso(duracion, clics):
    """
    Función (módulo) para calcular la clasificación de compromiso 
    de una sesión basándose en su duración y clics.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def generar_informe_sesiones():
    # Datos Iniciales: Matriz con al menos 5 filas de datos [ID, Duración, Clics]
    matriz_sesiones = [
        ["C001", 200, 10],  # Alto (>180 y >8)
        ["C002", 45, 5],    # Bajo (<60)
        ["C003", 120, 5],   # Medio (Otros casos)
        ["C004", 190, 2],   # Bajo (<3 clics)
        ["C005", 150, 9]    # Medio (No cumple ambas para Alto, ni para Bajo)
    ]
    
    print("=========================================")
    print("    INFORME DE COMPROMISO DE SESIONES    ")
    print("=========================================")
    print(f"{'ID Cliente':<15}{'Clasificación':<15}")
    print("-----------------------------------------")
    
    # Recorrido de la matriz para evaluar y listar los datos
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        # Llamado al módulo de lógica de negocio
        clasificacion = clasificar_compromiso(duracion, clics)
        
        # Salida: Generar informe
        print(f"{id_cliente:<15}{clasificacion:<15}")
    
    print("=========================================")

# Ejecución del programa
if __name__ == "__main__":
    generar_informe_sesiones()