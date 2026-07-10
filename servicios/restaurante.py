from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        self.productos = []
        self.clientes = []

    def registrar_producto(self, producto: Producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente: Cliente):
        self.clientes.append(cliente)

    def listar_productos(self):
        if not self.productos:
            print("No hay productos registrados.")
            return
        for prod in self.productos:
            print(prod.mostrar_informacion())

    def listar_clientes(self):
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cli in self.clientes:
            print(f"Cliente: {cli.nombre} | Tel: {cli.telefono} | Correo: {cli.correo}")

    def buscar_producto(self, nombre_buscar: str):
        encontrados = [p for p in self.productos if nombre_buscar.lower() in p.nombre.lower()]
        if not encontrados:
            print(f"No se encontraron productos que coincidan con '{nombre_buscar}'.")
            return
        for prod in encontrados:
            print(prod.mostrar_informacion())
