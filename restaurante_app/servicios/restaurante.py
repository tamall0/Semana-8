from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        """
        Clase de servicio encargada de administrar las colecciones del sistema.
        Almacena Bebidas y Productos dentro de la misma lista (sin duplicar colecciones).
        """
        self._productos: list[Producto] = []
        self._clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> bool:
        """
        Valida que el código no se repita antes de registrar un Producto o Bebida.
        """
        for p in self._productos:
            if p.codigo == producto.codigo:
                print(f"❌ Error: Ya existe un producto con el código '{producto.codigo}'.")
                return False
        self._productos.append(producto)
        print(f"✔ Producto registrado exitosamente: {producto.nombre}")
        return True

    def registrar_cliente(self, cliente: Cliente) -> bool:
        """
        Valida que la identificación no se repita antes de registrar un cliente.
        """
        for c in self._clientes:
            if c.identificacion == cliente.identificacion:
                print(f"❌ Error: Ya existe un cliente con la identificación '{cliente.identificacion}'.")
                return False
        self._clientes.append(cliente)
        print(f"✔ Cliente registrado exitosamente: {cliente.nombre}")
        return True

    def listar_productos(self) -> None:
        """
        Aplica polimorfismo ejecutando el método común 'mostrar_informacion()' 
        sin preguntar el tipo de objeto concreto ni usar condicionales de tipo.
        """
        print("\n========================================")
        print("          LISTADO DE PRODUCTOS")
        print("========================================")
        if not self._productos:
            print("No hay productos registrados en el sistema.")
        for producto in self._productos:
            producto.mostrar_informacion()
        print("========================================\n")

    def listar_clientes(self) -> None:
        """
        Muestra la lista de todos los clientes registrados.
        """
        print("\n========================================")
        print("          LISTADO DE CLIENTES")
        print("========================================")
        if not self._clientes:
            print("No hay clientes registrados del sistema.")
        for cliente in self._clientes:
            cliente.mostrar_informacion()
        print("========================================\n")