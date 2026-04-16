# ☕ Sistema de Inteligencia de Negocios - Cafetería

**Autor:** Valery Linares Hernández
**Fecha:** 15 de abril de 2026

## 📌 Descripción del Proyecto
Este proyecto es la solución al parcial práctico para refactorizar el sistema de datos de una cafetería. El objetivo principal es transformar datos crudos (archivos CSV sucios) en una base de datos relacional robusta, utilizando Python, Pandas, SQLite y aplicando Programación Orientada a Objetos (POO) para modularizar el código.

## 🚀 Arquitectura y Modularización (Bono POO Aplicado)
El sistema está estructurado en tres archivos principales para separar las responsabilidades:
1. `ETL_Cafeteria.py`: Clase responsable de la extracción, limpieza (normalización a 1NF, 2NF y 3NF) y exportación de datos utilizando Pandas.
2. `Database_Manager.py`: Clase que gestiona la conexión a SQLite, crea el esquema relacional asegurando las llaves foráneas (`FOREIGN KEY`) y maneja el CRUD.
3. `main.py`: Archivo orquestador principal que ejecuta el flujo completo del programa.

## 🛠️ Paso a Paso de la Solución

1. **Carga y Limpieza (Pandas y Normalización):** - Se leyeron los archivos `parcial_2_clientes_sucios.csv`, `parcial_2_proveedores_sucios.csv` y `parcial_2_productos_sucios.csv`.
   - Se separaron columnas compuestas (ej. `cliente_tipo` se dividió en `nombre` y `tipo`) para cumplir con la Primera Forma Normal (1NF).
   - Se estandarizó el formato de texto (Nombres Propios), se eliminaron símbolos de moneda (`$`) y se gestionaron los valores nulos (NaN).
   - Se convirtieron los tipos de datos correctamente (teléfonos a enteros, precios a flotantes).

2. **Exportación de Datos:** - Los DataFrames procesados se exportaron a tres nuevos archivos limpios: `parcial_2_clientes_limpios.csv`, `parcial_2_proveedores_limpios.csv` y `parcial_2_productos_limpios.csv`.

3. **Migración a SQLite:** - Se creó la base de datos `parcial_2_cafeteria.db`.
   - Se inyectaron los datos limpios en las tablas `clientes`, `proveedores` y `productos`.
   - Se activó `PRAGMA foreign_keys = ON;` para garantizar la integridad referencial.

4. **Arquitectura y CRUD:** - Se creó la tabla `ventas` vinculando `id_cliente` e `id_producto` mediante llaves foráneas.
   - Se implementaron y validaron operaciones de `INSERT` (crear venta), `UPDATE` (modificar cantidad), `DELETE` (eliminar venta) y un `SELECT` usando `JOIN` para traer el nombre del cliente, producto y calcular el total de la venta.

## 💻 Instrucciones de Ejecución

### Requisitos previos:
Asegúrate de tener Python instalado junto con la librería `pandas`. Si no la tienes, instálala usando:
```bash
pip install pandas