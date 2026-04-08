import Operaciones

def ejecutar_calculadora():
    print("--- Calculadora Modular ---")
    
    try:
        # 1. Solicitar los números al usuario
        a = float(input("Introduce el primer número: "))
        b = float(input("Introduce el segundo número: "))
        
        # 2. Solicitar la operación
        print("\nOpciones: suma, resta, multiplicacion, division")
        op = input("¿Qué operación desea hacer?: ").lower().strip()
        
        # 3. Lógica para llamar al módulo operaciones
        if op == "suma":
            resultado = Operaciones.sumar(a, b)
        elif op == "resta":
            resultado = Operaciones.restar(a, b)
        elif op == "multiplicacion":
            resultado = Operaciones.multiplicar(a, b)
        elif op == "division":
            resultado = Operaciones.dividir(a, b)
        else:
            resultado = None
            print("\nError: Operación no reconocida.")

        # 4. Mostrar el resultado final
        if resultado is not None:
            print(f"\n[!] El resultado de la {op} es: {resultado}")

    except ValueError:
        print("\nError: Por favor, introduce solo números válidos.")
    except Exception as e:
        print(f"\nOcurrió un error inesperado: {e}")

if __name__ == "__main__":
    ejecutar_calculadora()