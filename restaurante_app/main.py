# Importación de clases necesarias para el funcionamiento del restaurante
from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante
#Crear del restaurante
mi_restaurante = Restaurante("El Buen Sabor Amazónico")
# Crear de productos
producto1 = Producto("P01", "Maito de Pescado", 2.50)
producto2 = Producto("P02", "Pincho de Mayón", 3.00)
# Crear de clientes
cliente1 = Cliente("C01", "María López", "0967948278")
cliente2 = Cliente("C02", "Susana Montes", "0985897578")
# Agregar al sistema
mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)
mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)
# Mostrar productos y clientes
mi_restaurante.mostrar_productos()
mi_restaurante.mostrar_clientes()
