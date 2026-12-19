from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main() -> None:
    restaurante = Restaurante("Sabor Andino")
    restaurante.agregar_producto(Producto("P01", "Seco de pollo", 4.50))
    restaurante.agregar_producto(Producto("P02", "Jugo de mora", 1.75))
    restaurante.registrar_cliente(Cliente("0102030405", "Valeria Mendoza", "0991112233"))
    restaurante.mostrar_menu()
    print()
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()