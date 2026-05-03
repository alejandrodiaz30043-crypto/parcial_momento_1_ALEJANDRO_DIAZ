# main.py
empleados = []

while True:
    print("\n--- SISTEMA DE NÓMINA (RAMA MAIN) ---")
    print("1. Registrar Empleado")
    print("2. Calcular Nómina (Próximamente en rama feature)")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        # Opción 1: Registrar Empleado
        nombre = input("Nombre del empleado: ")
        salario_base = float(input("Salario base mensual: "))
        dias_trabajados = int(input("Días trabajados: "))
        
        # Guardamos la información en un diccionario
        empleado = {
            "nombre": nombre,
            "salario_base": salario_base,
            "dias_trabajados": dias_trabajados
        }
        empleados.append(empleado)
        print(f"Empleado {nombre} registrado con éxito.")

    elif opcion == "3":
        print("Saliendo del sistema...")
        break