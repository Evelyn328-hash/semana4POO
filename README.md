## Sistema Básico de Gestión de Restaurante
 
1. Descripción del Proyecto
 
Este proyecto consiste en el desarrollo de un sistema simple para la administración básica de un restaurante, implementado en Python aplicando los principios de la Programación Orientada a Objetos. Su finalidad es permitir registrar, almacenar y visualizar información de los productos disponibles y los clientes que acuden al establecimiento. Se busca una organización clara del código mediante el uso de módulos, facilitando su mantenimiento, lectura y escalabilidad.
 
2. Objetivos de Aprendizaje
 
- Comprender y aplicar los conceptos fundamentales de la Programación Orientada a Objetos.
- Aprender a organizar un proyecto en carpetas y módulos independientes según su función.
- Implementar clases con atributos, constructores y métodos para representar entidades del mundo real.
- Utilizar correctamente las importaciones entre archivos para reutilizar código.
- Desarrollar métodos para mostrar información de forma clara y ordenada en consola.
- Diferenciar responsabilidades entre las distintas partes del sistema.

3. Descripción de las Carpetas
 
El proyecto sigue una estructura organizada para separar cada tipo de componente:
 
-  modelos/ : Contiene las clases que representan las entidades o elementos del sistema. Aquí se definen sus características principales, sin incluir lógica de gestión compleja.
-  servicios/ : Almacena la clase encargada de administrar y operar con los datos definidos en los modelos. Contiene la lógica para agregar y mostrar información.
-  main.py : Es el punto de entrada principal del programa, donde se crean los objetos y se ejecutan las acciones del sistema.
-  README.md : Documentación que explica el funcionamiento, estructura y requisitos del proyecto.
 
4. Clases Implementadas
 
Se definieron tres clases con sus respectivos atributos y métodos:
 
## Producto 
 
Representa un plato disponible en el restaurante.
 
- Atributos:
-  id_producto : Identificador único del producto.
-  nombre : Nombre del artículo.
-  precio : Valor de venta.
- Métodos:
-  _init_() : Constructor que inicializa los datos al crear un objeto.
-  _str_() : Devuelve la información del producto en formato de texto legible.
 
## Cliente 
 
Representa a una persona que realiza pedidos o visita el restaurante.
 
- Atributos:
-  id_cliente : Identificador único del cliente.
-  nombre : Nombre completo.
-  telefono : Número de contacto.
- Métodos:
-  _init_() : Constructor para registrar los datos del cliente.
-  _str_() : Devuelve los datos del cliente en formato de texto.
 
## Restaurante 
 
Clase principal encargada de administrar todo el sistema.
 
- Atributos:
-  nombre : Nombre del establecimiento.
-  productos : Lista que almacena todos los productos registrados.
-  clientes : Lista que almacena todos los clientes registrados.
- Métodos:
-  agregar_producto() : Añade un nuevo producto al sistema.
-  agregar_cliente() : Registra un nuevo cliente.
-  mostrar_productos() : Muestra en pantalla la lista completa de productos.
-  mostrar_clientes() : Muestra en pantalla la lista completa de clientes.
 
5. Funcionamiento General
 
1. Se crea una instancia de la clase  Restaurante , que actúa como administrador.
2. Se crean objetos de tipo  Producto  y  Cliente  con sus datos correspondientes.
3. Los objetos creados se registran en las listas internas de la clase  Restaurante .
4. Al ejecutar los métodos de visualización, se recorre cada lista y se muestra la información de cada elemento.
 
6. Salida Esperada
 
Al ejecutar correctamente el programa, se muestra en consola la información organizada:

--- Productos ---
Producto(id_producto=P01, nombre='Maito de Pescado', precio=2.5)
Producto(id_producto=P02, nombre='Pincho de Mayón', precio=3.0)

--- Clientes ---
Cliente(id_cliente=C01, nombre='María López', telefono='0967948278')
Cliente(id_cliente=C02, nombre='Susana Montes', telefono='0985897578')

7. Ejecución del Programa

El programa se ejecuta desde el archivo "main.py"
 
8. Conceptos de Programación Orientada a Objetos Aplicados
 
- Clases y Objetos: Se definieron clases como plantillas y se crearon instancias concretas a partir de ellas.
- Encapsulamiento: Cada clase agrupa sus atributos y métodos relacionados, protegiendo su estructura interna.
- Constructor  _init_ : Método especial que inicializa los valores de cada objeto al momento de su creación.
- Método  _str_ : Permite representar el objeto como una cadena de texto legible para el usuario.
- Abstracción: Se modelaron solo las características esenciales de los elementos para el funcionamiento del sistema.
- Modularidad: El código se dividió en archivos independientes según su función, facilitando su reutilización y modificación.
- Separación de responsabilidades: Los modelos solo almacenan datos, mientras que la clase  Restaurante  se encarga de la gestión.