estudiantes = [
    ("Cesar", 85, 90, 78, 92),
    ("Padilla", 88, 76, 95),
    ("Javier", 100, 98),
    ("Joab", 70, 80, 75, 85, 90)
]

resultados = {}

for estudiante in estudiantes:
    nombre, *calificaciones = estudiante
    
    promedio = sum(calificaciones) / len(calificaciones)
    
    max_calif = max(calificaciones)
    min_calif = min(calificaciones)
    
    resultados[nombre] = {
        "promedio": promedio,
        "max": max_calif,
        "min": min_calif
    }

print("Resultados por estudiante:")
print("-" * 40)
for nombre, datos in resultados.items():
    print(f"{nombre}:")
    print(f"  Promedio: {datos['promedio']:.2f}")
    print(f"  Máxima: {datos['max']}")
    print(f"  Mínima: {datos['min']}")

estudiante_top = None
promedio_maximo = 0

for nombre, datos in resultados.items():
    promedio_actual = datos["promedio"]
    
    if promedio_actual > promedio_maximo:
        promedio_maximo = promedio_actual
        estudiante_top = nombre

print(f" Estudiante con el promedio más alto:")
print(f"   {estudiante_top} con {promedio_maximo:.2f} puntos")

estudiante_top_v2 = max(resultados.items(), key=lambda x: x[1]["promedio"])
print(f"\n(Verificación con max(): {estudiante_top_v2[0]} - {estudiante_top_v2[1]['promedio']:.2f})")