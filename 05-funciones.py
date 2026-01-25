def funcion1():
    print("hola mundo")

def funcion2(a, b):
    suma=a+b
    print("La suma de {} + {} = {}".format(a,b, suma))

def funcion3(a,b):
    return a+8

def main():
    funcion1()
    funcion2(2,4)
    resultado=funcion3(2,4)
    print("El resultaod de la funcion3 es; {}".format(resultado))
    