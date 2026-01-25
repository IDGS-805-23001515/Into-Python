import os

def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    resultado = 0
    for i in range(b):
        resultado += a
    return resultado

def division(a, b):
    if b == 0:
        return "Error: división entre cero"
    return a / b


opcion = 0

while opcion != 5:
    print("Calculadora, selecciona una opción")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Salir")

    opcion = int(input("Opción: "))

    if opcion >= 1 and opcion <= 4:
        num1 = int(input("Ingresa el primer número: "))
        num2 = int(input("Ingresa el segundo número: "))

        os.system("cls")

        if opcion == 1:
            print("Resultado:", suma(num1, num2))
        elif opcion == 2:
            print("Resultado:", resta(num1, num2))
        elif opcion == 3:
            print("Resultado:", multiplicacion(num1, num2))
        elif opcion == 4:
            print("Resultado:", division(num1, num2))

    elif opcion == 5:
        print("Programa finalizado")

    else:
        os.system("cls")
        print("Opción no válida")

    input("\nPresiona Enter para continuar...")
    os.system("cls")
