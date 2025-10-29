import unittest
from src.cuenta import Cuenta

class TestCuenta(unittest.TestCase):

    def test_saldo_inicial(self):
        cuenta = Cuenta()
        self.assertEqual(cuenta.saldo, 0)

    def test_ingreso(self):
        cuenta = Cuenta()
        cuenta.ingresar(100)
        self.assertEqual(cuenta.saldo, 100)
        cuenta.ingresar(50)
        self.assertEqual(cuenta.saldo, 150)

    def test_retiro(self):
        cuenta = Cuenta()
        cuenta.ingresar(200)
        cuenta.retirar(50)
        self.assertEqual(cuenta.saldo, 150)

    def test_retiro_saldo_insuficiente(self):
        cuenta = Cuenta()
        cuenta.ingresar(100)
        with self.assertRaises(ValueError):
            cuenta.retirar(200)

if __name__ == "__main__":
    unittest.main()
