from datetime import datetime
from cliente import Cliente

VALORES_ATENCION = {
    "limpieza": 50000,
    "calzas": 80000,
    "extraccion": 120000,
    "diagnostico": 30000
}

VALOR_CITA = {
    "particular": 20000,
    "eps": 10000,
    "prepagada": 15000
}

lista_clientes = []

# validar datos
def pedir_cedula():
    while True:
        c = input("Cedula: ")
        if c.isdigit():
            for cliente in lista_clientes:
                if cliente.cedula == c:
                    print("Cliente ya existe")
                    return None
            return c
        else:
            print("Cedula invalida")


def pedir_nombre():
    while True:
        n = input("Nombre: ")
        if n != "" and all(p.isalpha() or p.isspace() for p in n):
            return n
        else:
            print("Nombre invalido")


def pedir_telefono():
    while True:
        t = input("Telefono: ")
        if t.isdigit():
            return t
        else:
            print("Telefono invalido")


def pedir_opcion(mensaje, opciones):
    while True:
        op = input(mensaje).lower()
        if op in opciones:
            return op
        else:
            print("Opcion incorrecta")


def pedir_entero():
    while True:
        try:
            num = int(input("Cantidad: "))
            if num > 0:
                return num
            else:
                print("Numero invalido")
        except ValueError:
            print("Debe ingresar un numero")


def pedir_fecha():
    while True:
        f = input("Fecha (YYYY-MM-DD): ")
        try:
            datetime.strptime(f, "%Y-%m-%d")
            return f
        except ValueError:
            print("Fecha incorrecta")

# funciones para el menú
def registrar_cliente():
    print("\nRegistrar cliente")

    cliente = Cliente()

    cedula = pedir_cedula()
    if cedula is None:
        return

    cliente.cedula = cedula
    cliente.nombre = pedir_nombre()
    cliente.telefono = pedir_telefono()

    cliente.tipo_cliente = pedir_opcion(
        "Tipo cliente (particular/eps/prepagada): ", VALOR_CITA)

    cliente.tipo_atencion = pedir_opcion(
        "Tipo atencion (limpieza/calzas/extraccion/diagnostico): ", VALORES_ATENCION)

    if cliente.tipo_atencion == "limpieza" or cliente.tipo_atencion == "diagnostico":
        cliente.cantidad = 1
    else:
        cliente.cantidad = pedir_entero()

    cliente.prioridad = pedir_opcion(
        "Prioridad (normal/urgente): ", ["normal", "urgente"])

    cliente.fecha = pedir_fecha()

    cliente.total = VALOR_CITA[cliente.tipo_cliente] + \
        (VALORES_ATENCION[cliente.tipo_atencion] * cliente.cantidad)

    lista_clientes.append(cliente)
    print("Cliente guardado")


def buscar_cliente():
    cedula = input("Ingrese cedula: ")

    lista_ordenada = sorted(
        lista_clientes, key=lambda c: c.total, reverse=True)

    encontrado = None

    for cliente in lista_ordenada:
        if cliente.cedula == cedula:
            encontrado = cliente

    if encontrado is None:
        print("No existe")
    else:
        print(f"Cedula: {encontrado.cedula}")
        print(f"Nombre: {encontrado.nombre}")
        print(f"Total: {encontrado.total}")


def mostrar_resumen():
    print("\nResumen")

    print("Total clientes:", len(lista_clientes))

    total_ingresos = 0
    for cliente in lista_clientes:
        total_ingresos += cliente.total

    print("Ingresos:", total_ingresos)

    cont_extraccion = 0
    for cliente in lista_clientes:
        if cliente.tipo_atencion == "extraccion":
            cont_extraccion += 1

    print("Extracciones:", cont_extraccion)

    print("\nOrdenados por total:")

    lista_clientes.sort(key=lambda c: c.total, reverse=True)

    for cliente in lista_clientes:
        print(f"{cliente.cedula} - {cliente.nombre} - {cliente.total}")

# menú principal
def main():
    continuar = True

    while continuar:
        print("\nMenu") 
        print("1. Registrar")
        print("2. Buscar")
        print("3. Resumen")
        print("4. Salir")

        op = input("Opcion: ")

        if op == "1":
            registrar_cliente()
        elif op == "2":
            buscar_cliente()
        elif op == "3":
            mostrar_resumen()
        elif op == "4":
            continuar = False
        else:
            print("Opcion invalida")


if __name__ == "__main__":
    main()