from modelos.producto import Producto

class Bebida(Producto):
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, tamano: str):
        """
        Constructor de la clase hija Bebida, aplicando herencia.
        """
        super().__init__(codigo, nombre, categoria, precio)
        self.tamano: str = tamano

    def mostrar_informacion(self) -> None:
        """
        Sobrescribe el método de la clase base aplicando polimorfismo.
        Sustitución de Liskov: puede usarse exactamente igual que un Producto.
        """
        print(f"Código: {self.codigo} | [{self.categoria.upper()}] {self.nombre} ({self.tamano}) - Precio: ${self.precio:.2f}")