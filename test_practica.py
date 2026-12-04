#Instituto Politecnico Nacional
#Escuela Superior de Computo
#3BM2
#Recillas Palacios Raul
#Cruz Hernandez Alejandro
import unittest

from cuerpo_agua import Laguna
from evaluadores import EvaluadorFisico, EvaluadorQuimico, SistemaEvaluacion
from excepciones import ValorFueraDeRango
from medicion import MedicionAgua


class MedicionAguaTests(unittest.TestCase):
    def crear_medicion(self):
        return MedicionAgua("20/11/2026", 22, 7.2, 7, 4)

    def test_acepta_medicion_dentro_de_rangos(self):
        medicion = self.crear_medicion()

        self.assertTrue(medicion.valores_validos())
        self.assertEqual(medicion.get_ph(), 7.2)
        self.assertEqual(medicion.get_oxigeno(), 7)

    def test_rechaza_y_detalla_todos_los_valores_fuera_de_rango(self):
        with self.assertRaises(ValorFueraDeRango) as contexto:
            MedicionAgua("20/11/2026", -5, 15, 3, -2)

        mensaje = str(contexto.exception)
        for parametro in ("pH", "temperatura", "oxígeno", "turbidez"):
            self.assertIn(parametro, mensaje)

    def test_rechaza_oxigeno_no_finito(self):
        for oxigeno in (float("nan"), float("inf")):
            with self.subTest(oxigeno=oxigeno):
                with self.assertRaises(ValorFueraDeRango):
                    MedicionAgua("20/11/2026", 22, 7.2, oxigeno, 4)

    def test_actualizacion_quimica_invalida_no_modifica_parcialmente(self):
        medicion = self.crear_medicion()

        with self.assertRaises(ValorFueraDeRango):
            medicion.actualizar_valores_quimicos(8.1, 3)

        self.assertEqual(medicion.get_ph(), 7.2)
        self.assertEqual(medicion.get_oxigeno(), 7)

    def test_actualizacion_quimica_valida_modifica_ambos_valores(self):
        medicion = self.crear_medicion()

        medicion.actualizar_valores_quimicos(7.8, 8)

        self.assertEqual(medicion.get_ph(), 7.8)
        self.assertEqual(medicion.get_oxigeno(), 8)


class HerenciaYEvaluacionTests(unittest.TestCase):
    def test_laguna_hereda_y_sobrescribe_metodos_de_cuerpo_agua(self):
        laguna = Laguna("Laguna Azul", "Estado de México", 8, 3)

        self.assertIn("Tipo: Laguna", laguna.mostrar_informacion())
        self.assertIn("Profundidad: 8 metros", laguna.mostrar_informacion())
        self.assertIn("Evaluación particular de laguna", laguna.evaluar_estado())

    def test_mro_y_super_resuelven_metodo_repetido_en_el_primer_padre(self):
        self.assertEqual(
            SistemaEvaluacion.mro(),
            [SistemaEvaluacion, EvaluadorFisico, EvaluadorQuimico, object],
        )

        resultado = SistemaEvaluacion().metodo_repetido()

        self.assertIn("EvaluadorFisico", resultado)
        self.assertNotIn("EvaluadorQuimico", resultado)


if __name__ == "__main__":
    unittest.main()
