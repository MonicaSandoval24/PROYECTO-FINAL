## SmartStock & Sales Analytics

![Logo de SmartStock](./logosmartstock/logo.png)

# Descripción:

SmartStock & Sales Analytics es una aplicación de escritorio desarrollada en Python para la gestión de inventario y el registro de ventas y entradas de productos.

El sistema permite administrar productos, consultar existencias, identificar productos con stock bajo, registrar entradas de mercancía y realizar ventas mediante un carrito de compras. También permite consultar el historial de movimientos y analizar las ventas con un dashboard de indicadores y gráficos.

# Funcionalidades:

-Gestión de productos: registrar, modificar, buscar y eliminar productos.

-Alertas de stock bajo: los productos con existencias iguales o menores al mínimo se resaltan y se avisan después de cada venta.

-Entradas de mercadería: aumentan el stock y guardan proveedor y nota, con historial.

-Ventas: carrito de compras, validación de existencias, descuento automático del inventario e historial de ventas.

-Dashboard de ventas: ventas realizadas, ingresos totales, unidades vendidas, venta promedio, productos más vendidos e ingresos por día o por mes.

# Manual de usuario:

El manual de usuario se encuentra en el archivo Manual_de_usuario_SmartStock.pdf.

# Integrantes:

-Nombre: Adriana Michelle Rivera Chicas —Carnet: SMSS102325

-Nombre: Andrea María Angel Perez —Carnet: SMSS105025 

-Nombre: Mónica Esmeralda Sandoval Bonilla  —Carnet: SMSS03225

-Nombre: Kriscia Mariela Herrera Morales  —Carnet: SMSS013425

-Nombre: Alfredo José Perez García  —Carnet: SMSS084825

-Nombre: Diego Alexander Reyes Funes   —Carnet: SMSS092022

# Tecnologías y librerías:

Tecnología/Librerías:

Python | Versión: 3.14.6 

CustomTkinter  | Versión: 6.0.0 

darkdetect | Versión: 0.8.0 

packaging | Versión: 26.3 

SQLite | Versión: 3.50.4

Matplotlib | Versión: 3.11.2

# Instalacion y ejecucion

1. Descargar el proyecto:

-Ingresar al repositorio de SmartStock & Sales Analytics en GitHub.

-Hacer clic en el boton Code.

-Seleccionar Download ZIP.

-Extraer el archivo ZIP descargado en la ubicacion deseada.

2. Abrir la carpeta del proyecto:

-Abrir la carpeta extraida con Visual Studio Code o desde una terminal. Asegurarse de estar dentro de la carpeta donde se encuentran los archivos app.py y requirements.txt.

3. Instalar las dependencias:

-Abrir una terminal dentro de la carpeta del proyecto y ejecutar el siguiente comando:
py -m pip install -r requirements.txt

4. Ejecutar la aplicacion:

-En la misma terminal, ejecutar:
py app.py

Una vez completados estos pasos, SmartStock & Sales Analytics estara lista para utilizarse.

5. Datos de ejemplo (opcional):

-La base de datos smartstock.db ya incluye productos, entradas y ventas de ejemplo. Para volver a cargarlos desde cero se ejecuta:
py datos_ejemplo.py

-Este comando borra los datos existentes, por lo que no debe usarse con informacion real.
