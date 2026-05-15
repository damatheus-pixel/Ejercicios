saldoinicial=5000000
total_giros=0
total_depositos=0
ciclo=True 
while ciclo:
    print(''' sistema bancario
          1)girar 
          2)depositar 
          3)estado de cuenta 
          4)salir 
          ''')
    try:
        op=int(input("Seleccione:"))
        match op:
            case 1:
                print("Girar dinero")
                while True:
                    try:
                        giro=int(input("Ingrese monto a girar:"))
                        if giro>=5000:
                            break
                        else:
                            print("Ingrese un valor mayor o igual a 5000")
                    except ValueError:
                        print("ingrese numeros ")
                if saldoInicial>=giro:
                    saldoinicial = saldoinicial - giro 
                    print(f"Giro:{giro}")
                    print(f"Nuevo saldo:{saldoInicial}")
                    
            case 2:
                print("Depositar Dinero")
                while True:
                    try:
                        deposito=int(input("Ingrese monto a Depositar:"))
                        if deposito>=1000 and deposito<=300000:
                            break 
                        else:
                            print("limite de deposito entre 1000 y 3000")
                    except:
                        print("ingrese numeros")
                saldoInicial=saldoInicial+deposito 
                total_depositos=total_depositos+deposito
            case 3:
                print("estado de cuenta")
                print(f"saldo:{saldoinicial}")
                print(f"depositos: {total_depositos}")
                print(f"giros    :{total_giros}")
            case 4:
                ciclo=False
            case _:
                print("opcion incorrecta")
    except ValueError:
        