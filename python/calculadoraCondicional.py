print("====================================")
print("         MI CALCULADORA             ")
print("====================================")

while True:
    print("")
    print("¿Que operación deseas realizar?")
    print("1.Dividir")
    print("2.Multiplicar")
    print("3.Sumar")
    print("4.Restar")
    print("5.Salir")
    print("°=============================°")

    opción = input("Elige una opción")

    if opción == "1":
        num1 = input("Ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero:")
        num2 = int(num2)
        print("El resultado de la division es:",num1/num2)

    elif opción == "2":
        num1 = input("Ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero")
        num2 = int(num2)
        print("El resultado de la multiplicacion es:",num1*num2)
    elif opción == "3":
        num1 = input("Ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero:")
        num2 = int(num2)
        print("El resultado de la suma es:",num1 + num2)
    elif opción == "4":
        num1 = input("Ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero")
        num2 = int(num2)
        print("El resultado de la resta es:",num1 - num2)

    elif opción == "5":
    
        print("Gracias por usar la calculadora")
        break
    