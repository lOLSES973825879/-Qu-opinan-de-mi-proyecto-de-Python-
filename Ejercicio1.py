#Programa
print("Bienvenido a un programa en que paso a paso va a realizar operaciones matemáticas básicas")
dato1 = float(input("Ingrese el primer número: "))
dato2 = int(input("Elija la cantidad de veces que quiere realizar una operación al primer número: (Debe ser un número entero para que el programa funcione, por favor)"))
dato3 = 1
ses = int
pep = input("Elija operación matemática básica: +, -, *, /, **(potencia): ")
operaciones_básicas = ["+","-","*","/","**"]
consulta = int

def multiples_operaciones(dato1, dato2, dato3, ses, pep, operaciones_básicas, consulta):
    #Empieza el programa
    for i in range(100):
        
        #En caso de suma...
        if pep == "+":
            for i in range(dato2):
                ses = dato1 + dato3
                print(ses)
                dato3 += 1
        
        #En caso de resta...
        elif pep == "-":
            for i in range(dato2):
                ses = dato1 - dato3
                print(ses)
                dato3 += 1
        
        #En caso de multiplicación...
        if pep == "*":
            for i in range(dato2):
                ses = dato1 * dato3
                print(ses)
                dato3 += 1
        
        #En caso de división...
        if pep == "/":
            if dato1 or dato2 == 0:
                input(print("No se puede dividir entre 0, presione enter para continuar"))
                break
            else:
                ses = dato1 / dato2
                print(ses)
        
        
        #En caso de potencia...
        if pep == "**":
            for i in range(dato2):
                ses = dato1 ** dato3
                print(ses)
                dato3 += 1
        
        #En caso de que no coloque una operación válida
        if pep not in operaciones_básicas:
            print("Operacion no valida")
        
        #Acá se hace consulta en caso de que se vuelva a usar el programa
        consulta = input("¿Desea realizar otra operación? (s/n)")
        if consulta == "s":
            dato1 = float(input("Ingrese el primer número: "))
            dato2 = int(input("Elija la cantidad de veces que quiere sumar al primer número: "))
            dato3 = 1
            ses = int
            pep = input("Elija operación matemática básica: +, -, *, /, **(potencia): ")
        
        #Acá termina el programa en caso de no hacer más usos
        if consulta != "s":
            print("Gracias por usar el programa, recuerda, te admiro y no olvides tomar agua :D")
            input("Presiona enter para salir: ")
            break

multiples_operaciones(dato1, dato2, dato3, ses, pep, operaciones_básicas, consulta)
