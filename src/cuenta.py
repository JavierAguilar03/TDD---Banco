"""#Paso 1: Creamos cuenta tras error inicial
class Cuenta:
    #pass
    saldo=0

#Paso 2: Da error porque no existe clase cuenta
#Paso 3: Da error porque no existe atributo saldo
#paso 4: Creamos el método ingresar
    def ingresar(self, cantidad: float) -> None:
        #saldo += cantidad
        self.saldo = cantidad
        self.saldo += cantidad
"""


class Cuenta:
    def __init__(self):
        self.saldo = 0

    def ingresar(self, cantidad: float) -> None:
        if cantidad < 0:
            raise ValueError("No se puede ingresar una cantidad negativa")
        self.saldo += cantidad

    def retirar(self, cantidad: float) -> None:
        if cantidad < 0:
            raise ValueError("No se puede retirar una cantidad negativa")
        if cantidad > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= cantidad
