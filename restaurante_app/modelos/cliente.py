#Clase que representa a un cliente en el sistema del restaurante
class Cliente:
    #Constructor para inicializar los datos del cliente
    def __init__(self, id_cliente, nombre, telefono):
        #Datos del cliente
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.telefono = telefono
#Método para representar al cliente como una cadena de texto
    def __str__(self):
        return f"Cliente(id_cliente={self.id_cliente}, nombre='{self.nombre}', telefono='{self.telefono}')"    