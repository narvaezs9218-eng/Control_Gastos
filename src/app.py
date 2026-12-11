"""Control sencillo de gastos estudiantiles.

El programa funciona en la consola y guarda la información dentro de la
carpeta data/. No requiere instalar librerías externas.

Para ejecutarlo desde la carpeta principal del proyecto:
    python src/app.py
"""

import json
from datetime import date, timedelta
from pathlib import Path


# __file__ es la ruta de este archivo. parent.parent sube desde src/ hasta
# la carpeta principal del proyecto, para encontrar data/ sin depender de
# la carpeta desde la que se abrió PowerShell.
CARPETA_PROYECTO = Path(__file__).resolve().parent.parent
ARCHIVO_GASTOS = CARPETA_PROYECTO / "data" / "gastos.json"
ARCHIVO_PRESUPUESTO = CARPETA_PROYECTO / "data" / "presupuesto.txt"
CATEGORIAS = ["Transporte", "Almuerzo", "Copias", "Otros"]


def cargar_gastos():
    """Lee y devuelve la lista guardada en JSON.

    Devuelve una lista vacía cuando el archivo todavía no existe o no se
    puede leer. Así el programa puede iniciar aunque no haya datos previos.
    """
    if not ARCHIVO_GASTOS.exists():
        return []

    try:
        with open(ARCHIVO_GASTOS, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except (json.JSONDecodeError, OSError):
        print("No se pudo leer el archivo de gastos. Se empezará una lista nueva.")
        return []


def guardar_gastos(gastos):
    """Guarda la lista de gastos como texto JSON.

    ensure_ascii=False conserva las tildes y indent=4 hace el archivo más
    fácil de leer si alguien lo abre con un editor de texto.
    """
    ARCHIVO_GASTOS.parent.mkdir(exist_ok=True)
    with open(ARCHIVO_GASTOS, "w", encoding="utf-8") as archivo:
        json.dump(gastos, archivo, ensure_ascii=False, indent=4)


def cargar_presupuesto():
    """Lee el presupuesto guardado y lo convierte de texto a número.

    Si aún no se ha definido un presupuesto, devuelve 0.
    """
    if not ARCHIVO_PRESUPUESTO.exists():
        return 0

    try:
        with open(ARCHIVO_PRESUPUESTO, "r", encoding="utf-8") as archivo:
            return float(archivo.read())
    except (ValueError, OSError):
        return 0


def guardar_presupuesto(presupuesto):
    """Guarda el presupuesto semanal como texto."""
    ARCHIVO_PRESUPUESTO.parent.mkdir(exist_ok=True)
    with open(ARCHIVO_PRESUPUESTO, "w", encoding="utf-8") as archivo:
        archivo.write(str(presupuesto))


def pedir_valor(mensaje):
    """Pide un número mayor que cero y lo devuelve como float.

    El ciclo vuelve a preguntar hasta que se ingrese un valor válido.
    Se cambia la coma por punto para aceptar, por ejemplo, 8500,50.
    """
    while True:
        texto = input(mensaje).replace(",", ".")
        try:
            valor = float(texto)
            if valor > 0:
                return valor
            print("El valor debe ser mayor que cero.")
        except ValueError:
            print("Escribe un número válido, por ejemplo 8500.")


def registrar_gasto(gastos):
    """Pide los datos de un gasto, lo agrega a la lista y guarda los cambios.

    Cada gasto se representa con un diccionario. Sus claves describen qué
    dato contiene: fecha, categoría, descripción y valor.
    """
    print("\nCategorías:")
    # enumerate agrega un número a cada categoría para mostrar un menú.
    for numero, categoria in enumerate(CATEGORIAS, start=1):
        print(f"{numero}. {categoria}")

    # Comprobamos que la opción escrita corresponda a una categoría existente.
    while True:
        opcion = input("Elige una categoría: ")
        if opcion.isdigit() and 1 <= int(opcion) <= len(CATEGORIAS):
            categoria = CATEGORIAS[int(opcion) - 1]
            break
        print("Elige un número de la lista.")

    valor = pedir_valor("Valor del gasto en COP: ")
    descripcion = input("Descripción: ").strip()
    if descripcion == "":
        descripcion = categoria

    # Se acepta Enter para usar hoy; de lo contrario, se verifica el formato.
    while True:
        fecha = input("Fecha (AAAA-MM-DD) o Enter para hoy: ").strip()
        if fecha == "":
            fecha = date.today().isoformat()
            break
        try:
            date.fromisoformat(fecha)
            break
        except ValueError:
            print("La fecha no es válida. Prueba, por ejemplo, 2026-12-10.")

    gasto = {
        "fecha": fecha,
        "categoria": categoria,
        "descripcion": descripcion,
        "valor": valor,
    }
    gastos.append(gasto)
    guardar_gastos(gastos)
    print("Gasto guardado.\n")


def obtener_gastos_de_esta_semana(gastos):
    """Devuelve el lunes, el domingo y los gastos de la semana actual.

    weekday() representa lunes como 0 y domingo como 6. Por eso restamos
    ese número de días a hoy para encontrar el lunes de esta semana.
    """
    hoy = date.today()
    lunes = hoy - timedelta(days=hoy.weekday())
    domingo = lunes + timedelta(days=6)
    gastos_semana = []

    # Solo se incluyen las fechas dentro del rango lunes-domingo.
    for gasto in gastos:
        try:
            fecha_gasto = date.fromisoformat(gasto["fecha"])
            if lunes <= fecha_gasto <= domingo:
                gastos_semana.append(gasto)
        except (KeyError, ValueError):
            # Se salta cualquier registro que tenga una fecha incorrecta.
            continue

    return lunes, domingo, gastos_semana


def mostrar_resumen(gastos, presupuesto):
    """Imprime cada gasto semanal, calcula el total y compara el presupuesto.

    El total empieza en cero y aumenta con el valor de cada gasto de la semana.
    """
    lunes, domingo, gastos_semana = obtener_gastos_de_esta_semana(gastos)
    total = 0

    print(f"\nResumen semanal: {lunes} a {domingo}")
    if len(gastos_semana) == 0:
        print("Todavía no hay gastos esta semana.")

    for gasto in gastos_semana:
        print(
            f"{gasto['fecha']} | {gasto['categoria']} | "
            f"{gasto['descripcion']} | ${gasto['valor']:,.0f} COP"
        )
        total += gasto["valor"]

    print(f"Total gastado: ${total:,.0f} COP")
    if presupuesto > 0:
        restante = presupuesto - total
        if restante < 0:
            print(f"¡Alerta! Superaste el presupuesto por ${abs(restante):,.0f} COP.")
        else:
            print(f"Te quedan ${restante:,.0f} COP del presupuesto semanal.")
    else:
        print("Aún no has definido un presupuesto semanal.")


def cambiar_presupuesto():
    """Pide el presupuesto, lo guarda y lo devuelve para usarlo en el menú."""
    presupuesto = pedir_valor("Escribe tu presupuesto semanal en COP: $")
    guardar_presupuesto(presupuesto)
    print("Presupuesto guardado.\n")
    return presupuesto


def mostrar_menu():
    """Imprime las opciones disponibles."""
    print("=== Control de Gastos Estudiantiles ===")
    print("1. Registrar un gasto")
    print("2. Ver resumen semanal")
    print("3. Definir presupuesto semanal")
    print("4. Salir")


def main():
    """Carga los datos y coordina el menú hasta que el usuario decida salir."""
    gastos = cargar_gastos()
    presupuesto = cargar_presupuesto()

    # El menú se repite. La opción 4 ejecuta break para terminar el ciclo.
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            registrar_gasto(gastos)
        elif opcion == "2":
            mostrar_resumen(gastos, presupuesto)
        elif opcion == "3":
            presupuesto = cambiar_presupuesto()
        elif opcion == "4":
            print("Los datos quedaron guardados. ¡Hasta luego!")
            break
        else:
            print("Opción incorrecta. Escribe un número del 1 al 4.\n")


# Esta condición inicia el menú cuando se ejecuta este archivo directamente.
# También permite importar sus funciones desde otro archivo sin abrir el menú.
if __name__ == "__main__":
    main()
