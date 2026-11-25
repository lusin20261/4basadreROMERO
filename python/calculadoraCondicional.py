print("====================================")
print("         MI CALCULADORA             ")
print("====================================")

while True:
    print("")
    print("¿Que operación deseas realizar?")
    print("1.Dividir")
    print("2.Multiplicar")
    print("3.Salir")
    print("°=============================°")

    opción = input("Elige una opción")

    if opción == "1":
        num1 = input("Ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero:")
        num2 = int(num2)
        print("El resultado de la division es:",num1*num2)

    elif opción == "2":
        num1 = input("Ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero")
        num2 = int()         