from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente

def solicitar_producto(servicio: Restaurante) -> None:
    print("\n--- Registrar Producto General ---")
    codigo = input("Ingrese el código único: ").strip()
    nombre = input("Ingrese el nombre del producto: ").strip()
    categoria = input("Ingrese la categoría: ").strip()
    try:
        precio = float(input("Ingrese el precio: "))
        nuevo_producto = Producto(codigo, nombre, categoria, precio)
        servicio.registrar_producto(nuevo_producto)
    except ValueError:
        print("❌ Error: El precio debe ser un valor numérico.")

def solicitar_bebida(servicio: Restaurante) -> None:
    print("\n--- Registrar Bebida ---")
    codigo = input("Ingrese el código único: ").strip()
    nombre = input("Ingrese el nombre de la bebida: ").strip()
    categoria = input("Ingrese la categoría (ej. Bebidas): ").strip()
    try:
        precio = float(input("Ingrese el precio: "))
        tamano = input("Ingrese el tamaño/presentación (ej. 500ml, Familiar): ").strip()
        nueva_bebida = Bebida(codigo, nombre, categoria, precio, tamano)
        servicio.registrar_producto(nueva_bebida)
    except ValueError:
        print("❌ Error: El precio debe ser un valor numérico.")

def solicitar_cliente(servicio: Restaurante) -> None:
    print("\n--- Registrar Cliente ---")
    identificacion = input("Ingrese la identificación única: ").strip()
    nombre = input("Ingrese el nombre completo: ").strip()
    correo = input("Ingrese el correo electrónico: ").strip()
    nuevo_cliente = Cliente(identificacion, nombre, correo)
    servicio.registrar_cliente(nuevo_cliente)

def main():
    servicio_restaurante = Restaurante()
    
    while True:
        print("========================================")
        print("         SISTEMA DE RESTAURANTE")
        print("========================================")
        print("1. Registrar producto")
        print("2. Registrar bebida")
        print("3. Registrar cliente")
        print("----------------------------------------")
        print("4. Listar productos")
        print("5. Listar clientes")
        print("----------------------------------------")
        print("6. Salir")
        
        opcion = input("Seleccione una opción (1-6): ").strip()
        
        if opcion == "1":
            solicitar_producto(servicio_restaurante)
        elif opcion == "2":
            solicitar_bebida(servicio_restaurante)
        elif opcion == "3":
            solicitar_cliente(servicio_restaurante)
        elif opcion == "4":
            servicio_restaurante.listar_productos()
        elif opcion == "5":
            servicio_restaurante.listar_clientes()
        elif opcion == "6":
            print("\nSaliendo del sistema... ¡Hasta luego!")
            break
        else:
            print("❌ Opción inválida. Intente nuevamente.\n")

if __name__ == "__main__":
    main()