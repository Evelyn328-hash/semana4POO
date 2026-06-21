# Clase que representa a un producto en el sistema del restaurante
class Producto:

    #Constructor para inicializar los datos del producto
    def __init__(self, id_producto, nombre, precio):
        #Datos del producto
        self.id_producto = id_producto
        self.nombre = nombre
        self.precio = precio
        
    #Método para representar al producto como una cadena de texto    
    def __str__(self):
        return f"Producto(id_producto={self.id_producto}, nombre='{self.nombre}', precio={self.precio})"