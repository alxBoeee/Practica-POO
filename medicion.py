#Instituto Politecnico Nacional
#Escuela Superior de Computo
#3BM2
#Recillas Palacios Raul
#Cruz Hernandez Alejandro
import math

from excepciones import ValorFueraDeRango


class MedicionAgua:
    def __init__(self, fecha, temperatura, ph, oxigeno, turbidez):
        self.fecha = fecha
        self._temperatura = temperatura
        self.__ph = ph
        self.__oxigeno = oxigeno
        self.turbidez = turbidez

        errores = self.obtener_errores_validacion()
        if errores:
            raise ValorFueraDeRango("; ".join(errores))

    def get_ph(self):
        return self.__ph

    def set_ph(self, valor):
        if not math.isfinite(valor) or not 6.5 <= valor <= 8.5:
            raise ValorFueraDeRango(
                f"El pH debe estar entre 6.5 y 8.5. Valor recibido: {valor}"
            )
        self.__ph = valor

    def get_oxigeno(self):
        return self.__oxigeno

    def set_oxigeno(self, valor):
        if not math.isfinite(valor) or valor < 5:
            raise ValorFueraDeRango(
                f"El oxígeno disuelto debe ser mayor o igual a 5 mg/L. Valor recibido: {valor}"
            )
        self.__oxigeno = valor

    def actualizar_valores_quimicos(self, ph, oxigeno):
        errores = []
        if not math.isfinite(ph) or not 6.5 <= ph <= 8.5:
            errores.append(f"El pH debe estar entre 6.5 y 8.5. Valor recibido: {ph}")
        if not math.isfinite(oxigeno) or oxigeno < 5:
            errores.append(
                f"El oxígeno disuelto debe ser mayor o igual a 5 mg/L. Valor recibido: {oxigeno}"
            )
        if errores:
            raise ValorFueraDeRango("; ".join(errores))
        self.__ph = ph
        self.__oxigeno = oxigeno

    def get_temperatura(self):
        return self._temperatura

    def set_temperatura(self, valor):
        if not math.isfinite(valor) or not 0 <= valor <= 35:
            raise ValorFueraDeRango(
                f"La temperatura debe estar entre 0 y 35 °C. Valor recibido: {valor}"
            )
        self._temperatura = valor

    def get_turbidez(self):
        return self.turbidez

    def set_turbidez(self, valor):
        if not math.isfinite(valor) or not 0 <= valor <= 10:
            raise ValorFueraDeRango(
                f"La turbidez debe estar entre 0 y 10 NTU. Valor recibido: {valor}"
            )
        self.turbidez = valor

    def mostrar_informacion(self):
        return (
            f"Fecha: {self.fecha}\n"
            f"  pH: {self.__ph}\n"
            f"  Temperatura: {self._temperatura} °C\n"
            f"  Oxígeno disuelto: {self.__oxigeno} mg/L\n"
            f"  Turbidez: {self.turbidez} NTU"
        )

    def obtener_errores_validacion(self):
        errores = []
        if not math.isfinite(self.__ph) or not 6.5 <= self.__ph <= 8.5:
            errores.append(f"El pH debe estar entre 6.5 y 8.5 (recibido: {self.__ph})")
        if not math.isfinite(self._temperatura) or not 0 <= self._temperatura <= 35:
            errores.append(
                f"La temperatura debe estar entre 0 y 35 °C (recibida: {self._temperatura})"
            )
        if not math.isfinite(self.__oxigeno) or self.__oxigeno < 5:
            errores.append(
                f"El oxígeno disuelto debe ser mayor o igual a 5 mg/L (recibido: {self.__oxigeno})"
            )
        if not math.isfinite(self.turbidez) or not 0 <= self.turbidez <= 10:
            errores.append(
                f"La turbidez debe estar entre 0 y 10 NTU (recibida: {self.turbidez})"
            )
        return errores

    def valores_validos(self):
        return len(self.obtener_errores_validacion()) == 0
