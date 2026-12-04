#Instituto Politecnico Nacional
#Escuela Superior de Computo
#3BM2
#Recillas Palacios Raul
#Cruz Hernandez Alejandro
class EvaluadorFisico:
    def evaluar_temperatura(self, temperatura):
        return "Temperatura aceptable." if 0 <= temperatura <= 35 else "Temperatura fuera de rango."

    def evaluar_turbidez(self, turbidez):
        return "Turbidez aceptable." if 0 <= turbidez <= 10 else "Turbidez fuera de rango."

    def metodo_repetido(self):
        return "Método ejecutado por EvaluadorFisico"


class EvaluadorQuimico:
    def evaluar_ph(self, ph):
        return "pH aceptable." if 6.5 <= ph <= 8.5 else "pH fuera de rango."

    def evaluar_oxigeno(self, oxigeno):
        return "Oxígeno aceptable." if oxigeno >= 5 else "Oxígeno bajo."

    def metodo_repetido(self):
        return "Método ejecutado por EvaluadorQuimico"


class SistemaEvaluacion(EvaluadorFisico, EvaluadorQuimico):
    def metodo_repetido(self):
        resultado_padre = super().metodo_repetido()
        return f"SistemaEvaluacion sobrescribe el método; siguiente en MRO: {resultado_padre}"

    def evaluar_calidad(self, medicion):
        return [
            self.evaluar_ph(medicion.get_ph()),
            self.evaluar_temperatura(medicion.get_temperatura()),
            self.evaluar_oxigeno(medicion.get_oxigeno()),
            self.evaluar_turbidez(medicion.get_turbidez()),
        ]
