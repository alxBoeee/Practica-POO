#Instituto Politecnico Nacional
#Escuela Superior de Computo
#3BM2
#Recillas Palacios Raul
#Cruz Hernandez Alejandro
class ErrorMedicion(Exception):
    """Error base relacionado con las mediciones."""


class ValorFueraDeRango(ErrorMedicion):
    """Se usa cuando un parámetro ambiental no cumple su rango."""


class ErrorRegistro(Exception):
    """Se usa cuando una operación sobre el registro no es válida."""
