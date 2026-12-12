from colorama import Fore, init

gastos = []

def poner_gasto():
    motivo = input(Fore.GREEN + "Ingresa motivo del gasto: ")
    categoria = input(Fore.GREEN +"Ingrese categoria: ")
    valor = float(input(Fore.GREEN + "Ingresa el valor del gasto: "))
    
    if valor > 0: 
        gasto = {"motivo": motivo, 
                 "categoria": categoria, 
                 "valor": valor
                 }
        gastos.append(gasto)
        print(Fore.GREEN + "Gasto guardado con exito.")
    else:
      print(Fore.RED + "El valor debe ser mayor a 0.")
        
def mostrar_gastos():
        if len(gastos) == 0:
            print(Fore.YELLOW + "No hay gastos guardados.")
        else: 
            for gasto in gastos:
                print(Fore.BLUE + f"motivo: {gasto['motivo']}")
                print(Fore.BLUE + f"categoria: {gasto['categoria']}")
                print(Fore.BLUE + f"valor: {gasto['valor']}")
                
def calcular_total():
    total= 0
    for gasto in gastos:
        total = total + gasto["valor"]
        print(f"Total gastado: {total}")
        
def gastos_categoria():
     encontrar_categoria = input(Fore.GREEN + "Ingrese la categoria: ")
     total = 0
     encontrado = False
     for gasto in gastos:
            if gasto["categoria"] == encontrar_categoria:
                total = total + gasto["valor"]
                encontrado = True
            if encontrado:
                print(Fore.BLUE + "Total de la categoria", total)
            else:
                print(Fore.YELLOW + "No se encontro gastos en la categoria.")
                
def menu():
    while True:
        print(Fore.BLUE + "Opciones:")
        print(Fore.BLUE + "1. Poner gasto")
        print(Fore.BLUE + "2. Ver gastos")
        print(Fore.BLUE + "3. Calcular total de gastos")
        print(Fore.BLUE + "4. Gastos por categoria")
        print(Fore.BLUE + "5. Salir")

        opciones = input(Fore.GREEN + "Ingrese una opcion: ")
        if opciones == "1":
            poner_gasto()
        elif opciones == "2":
            mostrar_gastos()
        elif opciones == "3":
            calcular_total()
        elif opciones == "4":
            gastos_categoria()
        elif opciones == "5":
            print(Fore.GREEN + "Saliendo del programa.")
            break
        else:
            print(Fore.RED + "Opcion invalida. Intente de nuevo.")


menu()