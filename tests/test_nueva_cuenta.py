import unittest
from src.cuenta import Cuenta
class TestNuevaCuenta(unittest.TestCase):
    def test_nueva_cuenta(self) -> None:
        cuenta = Cuenta()
        self.assertEqual(cuenta.saldo,0)#Ahora vemos que tenemos que definir la variable saldo en Cuenta
        #self.assertTrue()
    
if __name__== '__main__':
    unittest.main()
#py -m unittest discover tests. Vemos que no existe Cuenta.