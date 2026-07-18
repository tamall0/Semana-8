class Producto:
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float):
        """
        Constructor de la clase base Producto.
        """
        self.codigo: str = codigo
        self.nombre: str = nombre
        self.categoria: str = categoria
        self.precio: float = precio

    def mostrar_informacion(self) -> None:
        """
        Muestra en consola los datos comunes del producto.
        """
        print(f"Código: {self.codigo} | [{self.categoria.upper()}] {self.nombre} - Precio: ${self.precio:.2f}")