# Importamos las clases Cliente y Producto desde sus respectivos módulos
from modelos.cliente import Cliente
from modelos.producto import Producto

# Clase que representa al restaurante, que contiene listas de productos y clientes, y métodos para agregar y mostrar estos elementos
class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []
    #Método para agregar un producto a la lista de productos del restaurante   
    def agregar_producto(self, producto):
        self.productos.append(producto)
    #Método para agregar un cliente a la lista de clientes del restaurante
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)
    #Método para mostrar la lista de productos registrados en el sistema
    def mostrar_productos(self):
        #Imprime un encabezado para indicar que se mostrarán los productos registrados en el sistema
        print("\n--- Productos----")
        #Recorre la lista e imprime cada producto utilizando su método __str__ para mostrar su información de manera legible
        for producto in self.productos:
            print(producto)
    #Método para mostrar la lista de clientes registrados en el sistema
    def mostrar_clientes(self):
        #Imprime un encabezado para indicar que se mostrarán los clientes registrados en el sistema
        print("\n--- Clientes----")
        #Recorre la lista e imprime cada cliente utilizando su método __str__ para mostrar su información de manera legible
        for cliente in self.clientes:
            print(cliente)
