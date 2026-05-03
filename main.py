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

    elif opcion == "2":
        # Opción 2: Lógica de Nómina
        print("\n--- RESULTADOS DE NÓMINA ---")
        if not empleados:
            print("No hay empleados registrados.")
        else:
            for e in empleados:
                # 1. Pago proporcional a días trabajados (Sueldo / 30 * días)
                sueldo_proporcional = (e["salario_base"] / 30) * e["dias_trabajados"]
                
                # 2. Auxilio de transporte (si gana menos de 2.600.000)
                auxilio = 0
                if e["salario_base"] < 2600000:
                    auxilio = (160000 / 30) * e["dias_trabajados"]
                
                # 3. Deducciones de ley: 8% total (Salud + Pensión)
                deducciones = sueldo_proporcional * 0.08
                
                # 4. Total Neto
                total_neto = sueldo_proporcional + auxilio - deducciones
                
                print(f"Empleado: {e['nombre']}")
                print(f"Sueldo Neto a pagar: ${total_neto:,.0f}")
                print("-" * 25)

    elif opcion == "3":
        print("Saliendo del sistema...")
        break