# Estudiante Juan Jose Herrera Zuñiga
# Carrera: Ingenieria de sistemas
# Programa de calculadora mejorado
try:
    numero_1 = float(input("Ingrese el primer número: "))
    numero_2 = float(input("Ingrese el segundo número: "))
except ValueError:
    print("Error: Debe ingresar números válidos.")
    exit()


operacion = input("Ingrese la operación (+, -, *, /): ")


resultado = None
mensaje_error = None

if operacion == '+':
    resultado = numero_1 + numero_2
elif operacion == '-':
    resultado = numero_1 - numero_2
elif operacion == '*':
    resultado = numero_1 * numero_2
elif operacion == '/':
    if numero_2 != 0:  
        resultado = numero_1 / numero_2
    else:
        mensaje_error = "Error: No se puede dividir por cero."
else:
    mensaje_error = "Error: Operación no válida."


if resultado is not None:
   
    if resultado.is_integer():
        print(f"\n✅ Resultado: {int(resultado)}")
    else:
        print(f"\n✅ Resultado: {resultado:.4f}")  # Mostrar solo 4 decimales
else:
    print(f"\n❌ {mensaje_error}")

print(f"\nOperación realizada: {numero_1} {operacion} {numero_2}")