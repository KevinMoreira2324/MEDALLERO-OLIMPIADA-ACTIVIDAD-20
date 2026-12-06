"""Sistema de Control de Medallero de Olimpiada (proyecto academico).

Programa basico con menu interactivo. Usa datos FICTICIOS.
Los registros se guardan en datos/registros.txt (una linea por participante,
campos separados por punto y coma).
"""

import os

ARCHIVO = os.path.join("datos", "registros.txt")
AREAS = [
    "Biologia", "Quimica", "Astronomia", "Matematicas", "Geografia",
    "Fisica", "Disenadores y Fabricadores", "Medio Ambiente", "Energias",
    "Programacion", "Redes y Ciberseguridad", "Robotica",
]
MEDALLAS = ["Oro", "Plata", "Bronce", "Ninguna"]


def cargar_registros():
    """Lee el archivo y devuelve una lista de diccionarios."""
    registros = []
    if not os.path.exists(ARCHIVO):
        return registros
    with open(ARCHIVO, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if linea == "":
                continue
            nombre, unidad, area, medalla = linea.split(";")
            registros.append({"nombre": nombre, "unidad": unidad,
                              "area": area, "medalla": medalla})
    return registros


def guardar_registro(registro):
    """Agrega un registro al final del archivo."""
    os.makedirs(os.path.dirname(ARCHIVO), exist_ok=True)
    with open(ARCHIVO, "a", encoding="utf-8") as archivo:
        archivo.write("{nombre};{unidad};{area};{medalla}\n".format(**registro))


def elegir_opcion(titulo, opciones):
    """Muestra una lista numerada y devuelve la opcion elegida."""
    print(titulo)
    for i, opcion in enumerate(opciones, start=1):
        print(f"  {i}. {opcion}")
    while True:
        texto = input("Seleccione un numero: ").strip()
        if texto.isdigit() and 1 <= int(texto) <= len(opciones):
            return opciones[int(texto) - 1]
        print("Opcion invalida. Intente de nuevo.")


def registrar_participante():
    nombre = input("Nombre del participante: ").strip()
    unidad = input("Unidad educativa: ").strip()
    if nombre == "" or unidad == "":
        print("El nombre y la unidad educativa son obligatorios.")
        return
    if ";" in nombre or ";" in unidad:
        print("No se permite el caracter ';'.")
        return
    area = elegir_opcion("Area de competencia:", AREAS)
    medalla = elegir_opcion("Medalla obtenida:", MEDALLAS)
    guardar_registro({"nombre": nombre, "unidad": unidad,
                      "area": area, "medalla": medalla})
    print("Participante registrado correctamente.")


def mostrar_participantes():
    registros = cargar_registros()
    if len(registros) == 0:
        print("No hay participantes registrados.")
        return
    print(f"{'Nombre':<22}{'Unidad':<22}{'Area':<18}{'Medalla'}")
    print("-" * 70)
    for r in registros:
        print(f"{r['nombre']:<22}{r['unidad']:<22}{r['area']:<18}{r['medalla']}")
    print(f"Total: {len(registros)} participante(s).")


def calcular_medallero(registros):
    """Cuenta las medallas por unidad educativa."""
    medallero = {}
    for r in registros:
        if r["medalla"] == "Ninguna":
            continue
        if r["unidad"] not in medallero:
            medallero[r["unidad"]] = {"Oro": 0, "Plata": 0, "Bronce": 0}
        medallero[r["unidad"]][r["medalla"]] += 1
    return medallero


def mostrar_medallero():
    medallero = calcular_medallero(cargar_registros())
    if len(medallero) == 0:
        print("Aun no hay medallas registradas.")
        return
    ordenado = sorted(medallero.items(),
                      key=lambda x: (-x[1]["Oro"], -x[1]["Plata"], -x[1]["Bronce"]))
    print(f"{'Unidad educativa':<24}{'Oro':>5}{'Plata':>7}{'Bronce':>8}")
    print("-" * 44)
    for unidad, m in ordenado:
        print(f"{unidad:<24}{m['Oro']:>5}{m['Plata']:>7}{m['Bronce']:>8}")


def buscar_por_area():
    area = elegir_opcion("Area a consultar:", AREAS)
    encontrados = [r for r in cargar_registros() if r["area"] == area]
    if len(encontrados) == 0:
        print(f"No hay participantes en {area}.")
        return
    for r in encontrados:
        print(f"- {r['nombre']} ({r['unidad']}) - Medalla: {r['medalla']}")


def mostrar_menu():
    print("\n" + "=" * 40)
    print("  CONTROL DE MEDALLERO DE OLIMPIADA")
    print("=" * 40)
    print("1. Registrar participante")
    print("2. Mostrar participantes")
    print("3. Mostrar medallero por unidad educativa")
    print("4. Buscar participantes por area")
    print("5. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()
        if opcion == "1":
            registrar_participante()
        elif opcion == "2":
            mostrar_participantes()
        elif opcion == "3":
            mostrar_medallero()
        elif opcion == "4":
            buscar_por_area()
        elif opcion == "5":
            print("Hasta pronto.")
            break
        else:
            print("Opcion invalida. Intente de nuevo.")


if __name__ == "__main__":
    main()
