print("HELLO USUARIO")
print("BIENVENIDO AMABLE  USUARIO")
#Este programa esta hecho con el fin de realizar diferentes procesos matematicos

#Se le pide al usuario escribir primer numero y segundo numero
num1 = int(input("Escriba primer numero: "))
num2 = int(input("Escriba segundo numero: "))
#Se le da un valor a la variable opcion
opcion = ""

#El valor de la variable opcion difiere de 3, entonces el MENU PRINCIPAL aparece en pantalla constantemente
while opcion != "3":
    print("MENU PRINCIPAL")
    print("1. Suma")
    print("2. Resta")
    print("3. Salida")
#El usuario elige una opcion del MENU PRINCIPAL
    opcion = input("Seleccione su opcion (1,2 o 3): ")
#Si el usuario elige 1, la variable opcion se le cambia el valor
    if opcion == "1":
        opcion = ""
#Al valer 1 la variable opcion, difiere de 2 y aparece el SUBMENU de 1. SUMA
        while opcion != "2":
            print("SUBMENU")
            print("1. Ejecutar Suma")
            print("2. Volver al menu")
#El usuario elige la opcion
            opcion = input("Seleccione su opcion (1 o 2): ")

            if opcion == "1":
                print("El resultado de la suma es", num1 + num2)
#Si eligio la opcion 2, vuelve al menu y se pone el comando break para que no se repita muchas veces
            elif opcion == "2":
                break

            else:
                print("Opcion invalida")
#El usuario eligio la opcion 2, entonces se le da un valor a la variable opcion
    elif opcion == "2":
        opcion = ""
#El valor de la variable opcion difiere de 2, por lo que aparece en pantalla el SUBMENU de 2. RESTA
        while opcion != "2":
            print("SUBMENU")
            print("1. Ejecutar Resta")
            print("2. Volver al menu")

            opcion = input("Seleccione su opcion (1 o 2): ")

            if opcion == "1":
                print("El resultado de la resta es", num1 - num2)

            elif opcion == "2":
                break

            else:
                print("Opcion invalida")
#Si el usuario elige la opcion 3, sale del programa
    elif opcion == "3":
        print("Saliendo del programa...")
        break

    else:
        print("Opcion invalida")