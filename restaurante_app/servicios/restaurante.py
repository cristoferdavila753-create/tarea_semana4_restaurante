from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.menu: list[Producto] = []
        self.clientes: list[Cliente] = []

    def agregar_producto(self, producto: Producto) -> None:
        self.menu.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        self.clientes.append(cliente)

    def mostrar_menu(self) -> None:
        print(f"--- Menú de {self.nombre} ---")
        for item in self.menu:
            print(item)

    def mostrar_clientes(self) -> None:
        print(f"--- Clientes registrados en {self.nombre} ---")
        for cliente in self.clientes:
            print(cliente)