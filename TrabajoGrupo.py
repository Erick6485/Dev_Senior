#SISTEMA DE GESTIÓN DE ESTUDIANTES

# Lista para almacenar estudiantes
estudiantes = []

#Registrar estudiante
def registrar_estudiante():
    nombre = input("Ingrese el nombre del estudiante: ")
    #Validar edad
    edad = 0
    while edad <= 0:
        edad = int(input("Ingrese la edad: "))
        if edad <= 0:
            print("Edad no válida. Por favor, ingrese un valor valido.")
        
    #Validar notas
    n1 = -1.0 
    while n1 < 0 or n1 > 5:
        n1 = float(input("Ingrese nota 1: "))
        if n1 < 0 or n1 > 5:
            print("Nota no válida. Por favor, ingrese un valor entre 0 y 5.")

    n2 = -1.0
    while n2 < 0 or n2 > 5:
        n2 = float(input("Ingrese nota 2: "))
        if n2 < 0 or n2 > 5:
            print("Nota no válida. Por favor, ingrese un valor entre 0 y 5.")

    n3 = -1.0
    while n3 < 0 or n3 > 5:
        n3 = float(input("Ingrese nota 3: "))
        if n3 < 0 or n3 > 5:
            print("Nota no válida. Por favor, ingrese un valor entre 0 y 5.")

    return nombre, edad, n1, n2, n3


#Calcular promedio de notas
def calcular_promedio(n1, n2, n3):
    promedio = (n1 + n2 + n3) / 3
    return promedio

#Evaluar estado académico
def evaluar_estado(promedio):
    if promedio >= 4.0:
        return "Aprobado"
    elif 3.0 <= promedio < 4.0:
        return "En recuperación"
    else:
        return "Reprobado"
    
#Menú principal
while True:
    print("===Sistema de Estudiantes===")
    print("1. Registrar estudiante")
    print("2. Mostrar resumen final")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre, edad, n1, n2, n3 = registrar_estudiante()
        promedio = calcular_promedio(n1, n2, n3)
        estado = evaluar_estado(promedio)
        print(f"\nEl promedio del estudiante es: {round(promedio, 2)}")
        print(f"El estado académico del estudiante es: {estado}")
        estudiantes.append({ "nombre": nombre,
                            "edad": edad,
                            "promedio": promedio,
                            "estado": estado })

    elif opcion == "2":
        total_estudiantes = len(estudiantes)
        if total_estudiantes == 0:
            print("No hay estudiantes registrados.")
            pass
        else:
            for est in estudiantes:
                print(f"\nNombre: {est['nombre']}")
                print(f"Promedio: {round(est['promedio'], 2)}")
                print(f"Estado académico: {est['estado']}")
            print("\nTotal de estudiantes registrados:", total_estudiantes)
            promedio_general = sum(est['promedio'] for est in estudiantes) / total_estudiantes
            print(f"Promedio general de todos los estudiantes: {round(promedio_general, 2)}")
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida. Por favor, seleccione una opción del menú.")