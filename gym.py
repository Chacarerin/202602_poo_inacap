class Clientes:
    def __init__(self, nombre, nsocio, pagos_al_dia):
        self.nombre = nombre
        self.nsocio = nsocio
        self.pagos_al_dia = pagos_al_dia


def verificar_ingreso(clientes):
    nombre = input("Ingrese el nombre del cliente: ")
    nsocio = input("Ingrese el número de socio del cliente: ")

    # Verifica si el cliente ya existe por su número de socio.
    cliente_existente = None
    for cliente in clientes:
        if cliente.nsocio == nsocio:
            cliente_existente = cliente
            break

    if cliente_existente is None:
        print(f"ERROR: El cliente {nombre} con número de socio {nsocio} no existe.")
        print("Acceso denegado.")
        return

    if cliente_existente.pagos_al_dia:
        print(f"Cliente encontrado: {cliente_existente.nombre} ({cliente_existente.nsocio}).")
        print("Pagos al día: SI")
        print("Puede entrar al gimnasio.")
    else:
        print(f"Cliente encontrado: {cliente_existente.nombre} ({cliente_existente.nsocio}).")
        print("Pagos al día: NO")
        print("No puede entrar al gimnasio.")


if __name__ == "__main__":
    clientes = [
        Clientes("Juan Perez", "12345", True),
        Clientes("Maria Soto", "67890", False),
    ]

    verificar_ingreso(clientes)