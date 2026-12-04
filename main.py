#Instituto Politecnico Nacional
#Escuela Superior de Computo
#3BM2
#Recillas Palacios Raul
#Cruz Hernandez Alejandro
from cuerpo_agua import Laguna
from evaluadores import SistemaEvaluacion
from excepciones import ErrorRegistro, ValorFueraDeRango
from manejador_errores import gestionar_error
from medicion import MedicionAgua


cuerpo = None
mediciones = []


def leer_float(texto):
    try:
        return float(input(texto).strip().replace(",", "."))
    except ValueError as error:
        raise ValorFueraDeRango("Debes introducir un número válido.") from error


def registrar_cuerpo():
    global cuerpo
    try:
        nombre = input("Nombre: ").strip()
        ubicacion = input("Ubicación: ").strip()
        tipo = input("Tipo: ").strip()
        if not nombre or not ubicacion or not tipo:
            raise ErrorRegistro("Nombre, ubicación y tipo son obligatorios.")
        if tipo.lower() != "laguna":
            raise ErrorRegistro("Esta práctica admite el registro como Laguna.")

        profundidad = leer_float("Profundidad (metros): ")
        puntos = int(input("Número de puntos de muestreo: ").strip())
        if profundidad < 0 or puntos < 1:
            raise ErrorRegistro("Profundidad y puntos de muestreo deben tener valores válidos.")

        cuerpo = Laguna(nombre, ubicacion, profundidad, puntos)
        print("\nCuerpo de agua registrado:")
        print(cuerpo.mostrar_informacion())
    except (ValueError, ErrorRegistro, ValorFueraDeRango) as error:
        gestionar_error(error)


def registrar_medicion():
    try:
        if cuerpo is None:
            raise ErrorRegistro("Primero registra un cuerpo de agua.")
        fecha = input("Fecha (dd/mm/aaaa): ").strip()
        ph = leer_float("pH: ")
        temperatura = leer_float("Temperatura (°C): ")
        oxigeno = leer_float("Oxígeno disuelto (mg/L): ")
        turbidez = leer_float("Turbidez (NTU): ")
        medicion = MedicionAgua(fecha, temperatura, ph, oxigeno, turbidez)
        mediciones.append(medicion)
        print("\nMedición registrada:")
        print(medicion.mostrar_informacion())
    except (ErrorRegistro, ValorFueraDeRango) as error:
        gestionar_error(error)


def consultar_medicion():
    try:
        if not mediciones:
            raise ErrorRegistro("No existe ninguna medición registrada.")
        print("\nSelecciona una medición:")
        for indice, medicion in enumerate(mediciones, start=1):
            print(f"{indice}. {medicion.fecha}")
        seleccion = int(input("Número: ").strip())
        if seleccion < 1 or seleccion > len(mediciones):
            raise ErrorRegistro("La medición seleccionada no existe.")
        print(mediciones[seleccion - 1].mostrar_informacion())
    except (ValueError, ErrorRegistro) as error:
        gestionar_error(error)


def modificar_medicion():
    try:
        if not mediciones:
            raise ErrorRegistro("No existe ninguna medición para modificar.")
        medicion = mediciones[-1]
        nuevo_ph = leer_float("Nuevo pH: ")
        nuevo_oxigeno = leer_float("Nuevo oxígeno disuelto (mg/L): ")
        medicion.actualizar_valores_quimicos(nuevo_ph, nuevo_oxigeno)
        print("\nMedición modificada:")
        print(medicion.mostrar_informacion())
    except (ErrorRegistro, ValorFueraDeRango) as error:
        gestionar_error(error)


def mostrar_menu():
    print("\nSISTEMA DE MONITOREO DE CALIDAD DEL AGUA")
    print("1. Registrar un cuerpo de agua.")
    print("2. Registrar una medición.")
    print("3. Consultar información del cuerpo de agua.")
    print("4. Consultar todas las mediciones registradas.")
    print("5. Evaluar la calidad del agua.")
    print("6. Mostrar el orden MRO del sistema de evaluación.")
    print("7. Salir.")


def ejecutar():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()
        try:
            if opcion == "1":
                registrar_cuerpo()
            elif opcion == "2":
                registrar_medicion()
            elif opcion == "3":
                if cuerpo is None:
                    raise ErrorRegistro("Todavía no se ha registrado un cuerpo de agua.")
                print("\n" + cuerpo.mostrar_informacion())
                print(cuerpo.evaluar_estado())
            elif opcion == "4":
                if not mediciones:
                    raise ErrorRegistro("No existe ninguna medición registrada.")
                print("\nMEDICIONES REGISTRADAS")
                for indice, medicion in enumerate(mediciones, start=1):
                    print(f"\nMedición {indice}")
                    print(medicion.mostrar_informacion())
                respuesta = input(
                    "\n¿Deseas modificar el pH y el oxígeno de la última medición? (s/n): "
                ).strip().lower()
                if respuesta == "s":
                    modificar_medicion()
            elif opcion == "5":
                if not mediciones:
                    raise ErrorRegistro("No existe ninguna medición registrada.")
                sistema = SistemaEvaluacion()
                medicion = mediciones[-1]
                print("\nEVALUACIÓN DE LA ÚLTIMA MEDICIÓN")
                for resultado in sistema.evaluar_calidad(medicion):
                    print("- " + resultado)
                print("- " + str(medicion.valores_validos()))
            elif opcion == "6":
                print("\nOrden MRO:")
                for clase in SistemaEvaluacion.mro():
                    print("- " + clase.__name__)
                sistema = SistemaEvaluacion()
                print("\nDemostración del método repetido:")
                print(sistema.metodo_repetido())
                print(
                    "La clase hija aparece primero, seguida por EvaluadorFisico, "
                    "EvaluadorQuimico y object."
                )
            elif opcion == "7":
                print("Programa finalizado.")
                break
            else:
                print("Opción no válida.")
        except (ErrorRegistro, ValorFueraDeRango) as error:
            gestionar_error(error)


if __name__ == "__main__":
    ejecutar()
