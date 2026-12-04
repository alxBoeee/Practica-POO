#Instituto Politecnico Nacional
#Escuela Superior de Computo
#3BM2
#Recillas Palacios Raul
#Cruz Hernandez Alejandro
from excepciones import ErrorMedicion, ErrorRegistro, ValorFueraDeRango


def gestionar_error(error):
    """Muestra un mensaje controlado según el tipo de excepción."""
    if isinstance(error, ValorFueraDeRango):
        print(f"[Valor fuera de rango] {error}")
    elif isinstance(error, ErrorMedicion):
        print(f"[Error de medición] {error}")
    elif isinstance(error, ErrorRegistro):
        print(f"[Error de registro] {error}")
    else:
        print(f"[Error inesperado controlado] {error}")
    return False
