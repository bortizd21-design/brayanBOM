def agregar_estudiante(lista_estudiantes, nombre, nota):
    
    estudiante = {
        "nombre": nombre,
        "nota": nota
    }
    lista_estudiantes.append(estudiante)


def mostrar_estudiantes(lista_estudiantes):
    
    if not lista_estudiantes:
        print("No hay estudiantes registrados.")
    else:
        for estudiante in lista_estudiantes:
            print(f"Nombre: {estudiante['nombre']} - Nota: {estudiante['nota']}")


def calcular_promedio(lista_estudiantes):
    
    
    if not lista_estudiantes:
        return 0
    
    suma = 0
    for estudiante in lista_estudiantes:
        suma += estudiante["nota"]
    
    promedio = suma / len(lista_estudiantes)
    return promedio



estudiantes = []

agregar_estudiante(estudiantes, "Ana", 4.5)
agregar_estudiante(estudiantes, "Luis", 3.8)
agregar_estudiante(estudiantes, "Carlos", 4.2)

print("\nLista de estudiantes:")
mostrar_estudiantes(estudiantes)

print("Promedio general:", calcular_promedio(estudiantes))
