import os

print("Inserta números para multiplicar")
num1 = int(input("Inserta el número 1: "))
num2 = int(input("Inserta el número 2: "))

os.system("cls")

resultado = 0
operacion = ""

for i in range(num2):
    resultado = resultado + num1
    if i < num2 - 1:
        operacion = operacion + str(num1) + " + "
    else:
        operacion = operacion + str(num1)

print(operacion, "=", resultado)
