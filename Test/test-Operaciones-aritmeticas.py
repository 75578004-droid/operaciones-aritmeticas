import unittest
from src.logica._pycache_.Operaciones_aritmeticas import operaciones_aritmeticas as OperacionesAritmeticas

class TestOperacionesAritmeticas(unittest.TestCase):
    def test_sumar_numeros_retornaSuma(self):
        #arranque
        sumando1 = 5
        sumando2 = 4
        resultadoesperado = 9

        # do
        operaciones = OperacionesAritmeticas()
        resultadoCalculado = operaciones.sumar(sumando1, sumando2)
        
        #assert
        self.assertEqual(resultadoesperado, resultadoCalculado) 

