class Cliente:
    def __init__(self, identificacion: str, nombre: str, correo: str):
        """
        Constructor de la clase Cliente.
        """
        self.identificacion: str = identificacion
        self.nombre: str = nombre
        self.correo: str = correo

    def mostrar_informacion(self) -> None:
        """
        Muestra en consola la información del cliente.
        """
        print(f"ID: {self.identificacion} | Nombre: {self.nombre} | Correo: {self.correo}")