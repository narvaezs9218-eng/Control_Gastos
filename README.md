# Control_Gastos

# Control de Gastos Estudiantiles

Aplicación de consola en Python para registrar gastos cotidianos, consultar el total de la semana y recibir una alerta cuando se supera el presupuesto semanal.

## Funcionalidades

- Registrar gastos de transporte, almuerzo, copias y otros.
- Guardar los gastos localmente en `data/gastos.json` y el presupuesto en `data/presupuesto.txt`.
- Consultar los gastos y el total de la semana actual (de lunes a domingo).
- Definir un presupuesto semanal y ver cuánto queda o cuánto se excedió.
- Validar valores y fechas ingresados.

## Demo

![Captura de la aplicación](img/demo.png)

## Instalación y uso

1. Clona el repositorio:
   ```bash
   git clone https://github.com/[usuario-github]/[nombre-del-repositorio].git
   ```
2. Entra a la carpeta del proyecto:
   ```bash
   cd control-gastos
   ```
3. Ejecuta la aplicación con Python 3:
   ```bash
   python src/app.py
   ```

No necesita instalar paquetes externos. Los datos se guardan en tu computador y no se envían a internet.

## Herramientas utilizadas

- Python 3
- Git y GitHub
- [Editor por completar: Thonny, VS Code u otro]
- [Herramienta de diseño por completar]

## Organización del código

El programa está dividido en funciones para que cada parte tenga una tarea clara:

- `cargar_gastos` y `guardar_gastos` leen y escriben los registros en formato JSON.
- `registrar_gasto` solicita la información y crea un diccionario para el nuevo gasto.
- `obtener_gastos_de_esta_semana` selecciona los gastos entre lunes y domingo.
- `mostrar_resumen` suma los valores de la semana y los compara con el presupuesto.
- `main` inicia el programa y controla el menú.

Los comentarios del archivo `src/app.py` explican conceptos como listas, diccionarios, validación de datos y el ciclo del menú.

## Cómo contribuir

Las sugerencias y mejoras son bienvenidas. Abre un Issue para reportar un problema o proponer una idea. Para aportar código, crea una rama, realiza cambios pequeños y envía un Pull Request con una descripción clara.

## Licencia

Este proyecto se distribuye bajo la licencia MIT. Consulta el archivo `LICENSE`.

## Autor

- Sebastian Narvaez 
Proyecto para la asignatura Software de Código Abierto, Ingeniería de Software, IUDC.
