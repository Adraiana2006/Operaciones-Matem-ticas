import Operaciones

try:
    a = float(input("Introduce el primer número: "))
    b = float(input("Introduce el segundo número: "))
    op = input("Operación (suma, resta, multiplicacion, division): ").lower()

    if op == "suma":
        res = operaciones.sumar(a, b)
    elif op == "resta":
        res = operaciones.restar(a, b)
    elif op == "multiplicacion":
        res = operaciones.multiplicar(a, b)
    elif op == "division":
        res = operaciones.dividir(a, b)
    else:
        res = "Operación no reconocida"

    print(f"Resultado: {res}")

except ValueError:
    print("Error: Por favor introduce solo números.")