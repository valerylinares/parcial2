import sqlite3
import pandas as pd

class DatabaseManager:
    def __init__(self, db_name="parcial_2_cafeteria.db"):
        self.db_name = db_name
        self.conn = sqlite3.connect(self.db_name)
        self.cursor = self.conn.cursor()
        self._habilitar_fks()

    def _habilitar_fks(self):
        """Asegura que las llaves foráneas se respeten en SQLite"""
        self.cursor.execute("PRAGMA foreign_keys = ON;")
        self.conn.commit()

    def inicializar_esquema(self):
        """Crea las tablas asegurando las llaves foráneas para las ventas."""
        # Creación de tablas base (Puedes ajustarlas según tus columnas finales)
        self.cursor.executescript('''
            DROP TABLE IF EXISTS ventas;
            DROP TABLE IF EXISTS productos;
            DROP TABLE IF EXISTS proveedores;
            DROP TABLE IF EXISTS clientes;
            
            CREATE TABLE clientes (
                id_cliente INTEGER PRIMARY KEY,
                email TEXT,
                telefono INTEGER,
                edad INTEGER,
                fecha_nacimiento TEXT,
                nombre TEXT,
                tipo TEXT
            );
            
            CREATE TABLE proveedores (
                nit_proveedor INTEGER PRIMARY KEY,
                contacto TEXT,
                telefono INTEGER,
                email TEXT,
                empresa TEXT,
                ciudad TEXT
            );
            
            CREATE TABLE productos (
                id_producto INTEGER PRIMARY KEY,
                precio REAL,
                stock INTEGER,
                fecha_vencimiento TEXT,
                nombre_producto TEXT,
                categoria TEXT
            );

            CREATE TABLE ventas (
                id_venta INTEGER PRIMARY KEY AUTOINCREMENT,
                id_cliente INTEGER,
                id_producto INTEGER,
                cantidad INTEGER,
                fecha_venta TEXT,
                FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente),
                FOREIGN KEY (id_producto) REFERENCES productos(id_producto)
            );
        ''')
        self.conn.commit()

    def poblar_tablas_desde_csv(self):
        """Lee los CSV limpios y los inyecta a la DB"""
        df_clientes = pd.read_csv("parcial_2_clientes_limpios.csv")
        df_proveedores = pd.read_csv("parcial_2_proveedores_limpios.csv")
        df_productos = pd.read_csv("parcial_2_productos_limpios.csv")

        df_clientes.to_sql('clientes', self.conn, if_exists='append', index=False)
        df_proveedores.to_sql('proveedores', self.conn, if_exists='append', index=False)
        df_productos.to_sql('productos', self.conn, if_exists='append', index=False)
        print("✅ Base de datos poblada con DataFrames limpios.")

    # ====== CRUD DE VENTAS ======
    def insert_venta(self, id_cliente, id_producto, cantidad, fecha_venta):
        query = "INSERT INTO ventas (id_cliente, id_producto, cantidad, fecha_venta) VALUES (?, ?, ?, ?)"
        self.cursor.execute(query, (id_cliente, id_producto, cantidad, fecha_venta))
        self.conn.commit()
        print("✅ Venta registrada.")

    def select_ventas_join(self):
        query = '''
            SELECT v.id_venta, c.nombre, p.nombre_producto, v.cantidad, (v.cantidad * p.precio) as total, v.fecha_venta
            FROM ventas v
            JOIN clientes c ON v.id_cliente = c.id_cliente
            JOIN productos p ON v.id_producto = p.id_producto
        '''
        return pd.read_sql_query(query, self.conn)

    def update_venta(self, id_venta, nueva_cantidad):
        query = "UPDATE ventas SET cantidad = ? WHERE id_venta = ?"
        self.cursor.execute(query, (nueva_cantidad, id_venta))
        self.conn.commit()
        print(f"✅ Venta {id_venta} actualizada.")

    def delete_venta(self, id_venta):
        query = "DELETE FROM ventas WHERE id_venta = ?"
        self.cursor.execute(query, (id_venta,))
        self.conn.commit()
        print(f"✅ Venta {id_venta} eliminada.")

    def cerrar_conexion(self):
        self.conn.close()