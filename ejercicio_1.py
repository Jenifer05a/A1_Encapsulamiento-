class CuentaBancaria:
    def __init__(self, titular:str, saldo:float):
        self.__titular=titular
        self.__saldo=saldo
        
        
    def depositar(self, cantidad:float):
        if cantidad > 0:
            self.__saldo += cantidad
            print(f"La cantidad depositada es de: {cantidad} y la cuenta aumento a {self.__saldo}")
        else:
            print("La cantidad no puede se menor a 0")
            
    
    def retirar(self, cantidad:float):
        if cantidad > 0 and cantidad <= self.__saldo:
            self.__saldo -= cantidad
            print(f"La cantidad retirada es de: {cantidad} queda en cuenta {self.__saldo}")
        elif cantidad < 0:
            print("No se permiten retiros negativos")
        else:
            print("Fondos insuficientes")
    
    def consultar_saldo(self):
        print(f"Su saldo es de {self.__saldo}")
    
    def consultar_titular(self):
        print (f"El titular es: {self.__titular}")
    
def menu():
    print("OPERACIONES")
    print("1.- Depositar")
    print("2.- Retirar")
    print("3.- Consultar saldo")
    print("4.- Consultar titular")
    return int(input("Elige la operacion a realizar:"))


def main():
    titular=input("Ingresa el nombre del titular:")
    cantidad=int(input("Ingresa la cantidad inicial:"))
    
    cuenta_1=CuentaBancaria(titular, cantidad)
    
    while True:
        opcion = menu()
        if opcion == 1:
            cantidad=int(input("Ingresa la cantidad a depositar:"))
            cuenta_1.depositar(cantidad)
        elif opcion == 2:
            cantidad=int(input("Ingresa la cantidad a retirar:"))
            cuenta_1.retirar(cantidad)
        elif opcion == 3:
            cuenta_1.consultar_saldo()
        elif opcion == 4:
            cuenta_1.consultar_titular()
        elif opcion == 5:
            break 
        else:
            print("Opcion no valida")
            
if __name__ == "__main__":
    main()
                