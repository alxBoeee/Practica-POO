# Práctica MonitorAgua

## Descripción general

Aplicación de consola en Python para registrar un cuerpo de agua, almacenar mediciones de pH, temperatura, oxígeno disuelto y turbidez, y evaluarlas con criterios didácticos.

## Crear y activar el entorno virtual

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
python --version
```

## Ejecutar

Desde la carpeta `Practica_MonitorAgua`:

```powershell
python main.py
```

## Pruebas

Ejecuta las pruebas automáticas de validación:

```powershell
python -m unittest discover -v
```

## Módulos

- `main.py`: menú, captura de datos e integración.
- `cuerpo_agua.py`: clases `CuerpoAgua` y `Laguna`.
- `medicion.py`: clase `MedicionAgua` y validación de rangos.
- `evaluadores.py`: evaluadores físicos y químicos y el MRO múltiple.
- `excepciones.py`: excepciones personalizadas.
- `manejador_errores.py`: gestión controlada de errores.

## Conceptos de POO

`Laguna` hereda de `CuerpoAgua`, reutiliza su constructor con `super()` y sobrescribe `mostrar_informacion()` y `evaluar_estado()`. Los atributos protegidos comienzan con un guion y los privados con doble guion.

`SistemaEvaluacion` hereda de `EvaluadorFisico` y `EvaluadorQuimico`. `SistemaEvaluacion.mro()` muestra el orden de búsqueda de métodos: primero la clase hija, después `EvaluadorFisico`, `EvaluadorQuimico` y finalmente `object`. Al existir `metodo_repetido()` en ambos padres, se utiliza primero la definición según ese orden.

## Flujo de ramas

El trabajo avanza en una sola dirección: `dev` → `test` → `main`. Antes de integrar `dev` en `test`, se revisa el diff completo y se ejecutan las pruebas. Antes de integrar `test` en `main`, se vuelve a revisar el diff y se repiten las pruebas sobre `test`. Si una revisión o prueba falla, se detiene el avance hasta corregirlo y repetir la validación. En este repositorio local, las revisiones y merges son manuales; para exigir aprobaciones de forma automática se necesita alojar el repositorio en un servidor con protección de ramas.
