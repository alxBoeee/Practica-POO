#Instituto Politecnico Nacional
#Escuela Superior de Computo
#3BM2
#Recillas Palacios Raul
#Cruz Hernandez Alejandro
class CuerpoAgua:
    def __init__(self, nombre, ubicacion, tipo):
        self.nombre = nombre
        self._ubicacion = ubicacion
        self.__tipo = tipo

    def get_tipo(self):
        return self.__tipo

    def set_tipo(self, tipo):
        self.__tipo = tipo

    def mostrar_informacion(self):
        return (
            f"Nombre: {self.nombre}\n"
            f"Ubicación: {self._ubicacion}\n"
            f"Tipo: {self.__tipo}"
        )

    def evaluar_estado(self):
        return "La información general del cuerpo de agua fue registrada."


class Laguna(CuerpoAgua):
    def __init__(self, nombre, ubicacion, profundidad, numero_puntos_muestreo):
        super().__init__(nombre, ubicacion, "Laguna")
        self.profundidad = profundidad
        self.numero_puntos_muestreo = numero_puntos_muestreo

    def mostrar_informacion(self):
        return (
            super().mostrar_informacion()
            + f"\nProfundidad: {self.profundidad} metros"
            + f"\nPuntos de muestreo: {self.numero_puntos_muestreo}"
        )

    def evaluar_estado(self):
        if self.profundidad >= 5:
            detalle = "La laguna presenta una profundidad adecuada para muestreo."
        else:
            detalle = "La laguna es somera; se recomienda cuidado al muestrear."
        return f"Evaluación particular de laguna: {detalle}"
