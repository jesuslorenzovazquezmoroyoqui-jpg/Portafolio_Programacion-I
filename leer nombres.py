calificaciones = []

while True:
    print("\n--- Sistema de Calificaciones ---")
    print("1. Agregar calificación")
    print("2. Ver lista de calificaciones")
    print("3. Buscar alumno")
    print("4. Salir")
    
    opcion = input("Elige una opción (1-4): ")
    
    if opcion == "1":
        nombre = input("Ingresa el nombre del alumno: ")
        calificacion = input(f"Agrega la calificación de {nombre}: ")
        
        calificaciones.append({"Nombre": nombre, "Calificacion": calificacion})
        print(f"Calificación de {nombre} agregada con éxito.")
        
    elif opcion == "2":
        if not calificaciones: 
            print("La lista está vacía. Aún no hay alumnos registrados.")
        else:
            print("\n--- Lista de Alumnos y Calificaciones ---")
            for alumno in calificaciones:
                print(f"{alumno['Nombre']} - Calificación: {alumno['Calificacion']}")
                
    elif opcion == "3":
        if not calificaciones:
            print("No hay alumnos registrados para buscar.")
        else:
            busqueda = input("Ingresa el nombre del alumno a buscar: ")
            encontrado = False
            
            for alumno in calificaciones:
                if alumno["Nombre"].lower() == busqueda.lower():
                    print(f"Resultado encontrado: {alumno['Nombre']} tiene una calificación de {alumno['Calificacion']}")
                    encontrado = True
                    break
            
            if not encontrado:
                print(f"El alumno '{busqueda}' no se encuentra en la lista.")
                
    elif opcion == "4":
        print("Saliendo del programa... ¡Hasta luego!")
        break
        
    else:
        print("Opción no válida. Por favor, elige un número del 1 al 4.")