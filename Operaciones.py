# operaciones.py

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    # Una forma más elegante de validar
    return a / b if b != 0 else "Error: Divisor es cero"

# Creamos un "mapeo" de palabras a funciones
ACCIONES = {
    "suma": sumar,
    "resta": restar,
    "multiplicacion": multiplicar,
    "division": dividir
}