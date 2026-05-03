import re

# --- CONSTANTES ---
SALARIO_MINIMO = 1300000
TOPE_AUXILIO = 2 * SALARIO_MINIMO
VALOR_AUXILIO_TRANSPORTE = 160000
PORCENTAJE_DEDUCCIONES = 0.08  # 4% Salud + 4% Pensión

# --- ALMACENAMIENTO ---
empleados = []

# --- FUNCIÓN OPCIÓN 1 ---
def registrar_empleado():
    print("\n--- REGISTRAR NUEVO EMPLEADO ---")
    nombre = input("Nombre completo: ").strip()

    # Validación de Salario Base
    while True:
        try:
            salario = float(input("Salario base mensual: "))
            if salario <= 0:
                print("Error: El salario debe ser mayor a 0.")
                continue
            break
        except ValueError:
            print("Error: Ingrese un valor numérico válido.")

    # Validación de Días Trabajados
    while True:
        try:
            dias = int(input("Días trabajados (1-30): "))
            if 1 <= dias <= 30:
                break
            print("Error: Los días deben estar entre 1 y 30.")
        except ValueError:
            print("Error: Ingrese un número entero válido.")

    empleado = {
        "nombre": nombre,
        "salario_base": salario,
        "dias_trabajados": dias
    }
    empleados.append(empleado)
    print(f"¡Empleado {nombre} registrado con éxito!")

# --- FUNCIÓN OPCIÓN 2 ---
def calcular_nomina():
    print("\n--- CÁLCULO DE NÓMINA ---")
    if not empleados:
        print("No hay empleados registrados en el sistema.")
        return

    # Encabezado de tabla para que se vea ordenado
    print(f"{'Nombre':<15} | {'Días':<5} | {'Sueldo':<12} | {'Auxilio':<10} | {'Deduc.':<10} | {'Neto':<12}")
    print("-" * 80)

    for e in empleados:
        # Pago proporcional a los días trabajados
        sueldo_proporcional = (e["salario_base"] / 30) * e["dias_trabajados"]
        
        # Auxilio de transporte (Solo si gana menos de 2 salarios mínimos)
        auxilio = 0
        if e["salario_base"] < TOPE_AUXILIO:
            auxilio = (VALOR_AUXILIO_TRANSPORTE / 30) * e["dias_trabajados"]
        
        # Deducciones de salud y pensión (8% sobre el sueldo proporcional)
        descuento = sueldo_proporcional * PORCENTAJE_DEDUCCIONES
        
        # Total a pagar
        neto = sueldo_proporcional + auxilio - descuento

        print(f"{e['nombre']:<15} | {e['dias_trabajados']:<5} | ${sueldo_proporcional:>10,.0f} | ${auxilio:>8,.0f} | ${descuento:>8,.0f} | ${neto:>10,.0f}")

# --- MENÚ PRINCIPAL ---
def menu():
    while True:
        print("\n--- SISTEMA DE NÓMINAS STARTUP ---")
        print("1. Registrar empleado")
        print("2. Calcular nómina")
        print("3. Salir")
        
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_empleado()
        elif opcion == "2":
            calcular_nomina()
        elif opcion == "3":
            print("Cerrando sistema...")
            break
        else:
            print("Opción inválida, intente de nuevo.")

if __name__ == "__main__":
    menu()