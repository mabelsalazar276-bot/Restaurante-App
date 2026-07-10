from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    sistema = Restaurante()

    while True:
        print("\n--- SISTEMA DE GESTIÓN RESTAURANTE ---")
        print("1. Registrar Producto")
        print("2. Registrar Cliente")
        print("3. Listar Productos")
        print("4. Listar Clientes")
        print("5. Buscar Producto")
        print("6. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                nombre = input("Nombre del producto: ")
                categoria = input("Categoría: ")
                precio = float(input("Precio: "))
                nuevo_prod = Producto(nombre, categoria, precio)
                sistema.registrar_producto(nuevo_prod)
                print("¡Producto registrado con éxito!")
            except ValueError as e:
                print(f"Error: {e}")

        elif opcion == "2":
            nombre = input("Nombre del cliente: ")
            telefono = input("Teléfono: ")
            correo = input("Correo: ")
            nuevo_cli = Cliente(nombre, telefono, correo)
            sistema.registrar_cliente(nuevo_cli)
            print("¡Cliente registrado con éxito!")

        elif opcion == "3":
            print("\n--- LISTA DE PRODUCTOS ---")
            sistema.listar_productos()

        elif opcion == "4":
            print("\n--- LISTA DE CLIENTES ---")
            sistema.listar_clientes()

        elif opcion == "5":
            nombre_b = input("Ingrese el nombre del producto a buscar: ")
            print("\n--- RESULTADOS DE BÚSQUEDA ---")
            sistema.buscar_producto(nombre_b)

        elif opcion == "6":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    main()
