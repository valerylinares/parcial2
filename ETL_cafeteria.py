import pandas as pd
import numpy as np

class ETLCafeteria:
    def __init__(self):
        self.df_clientes = None
        self.df_proveedores = None
        self.df_productos = None

    def extraer_datos(self):
        """Carga los datos sucios desde los CSV."""
        self.df_clientes = pd.read_csv("parcial_2_clientes_sucios.csv")
        self.df_proveedores = pd.read_csv("parcial_2_proveedores_sucios.csv")
        self.df_productos = pd.read_csv("parcial_2_productos_sucios.csv")

    def transformar_clientes(self):
        # 1. Separar 'cliente_tipo' en 'nombre' y 'tipo'
        self.df_clientes[['nombre', 'tipo']] = self.df_clientes['cliente_tipo'].str.split(' - ', expand=True)
        # 2. Normalizar texto (Nombres propios)
        self.df_clientes['nombre'] = self.df_clientes['nombre'].str.title()
        self.df_clientes['tipo'] = self.df_clientes['tipo'].str.title()
        # 3. Eliminar columna sucia
        self.df_clientes.drop(columns=['cliente_tipo'], inplace=True)
        # 4. Manejo de nulos
        self.df_clientes['email'] = self.df_clientes['email'].fillna('Sin registro')
        self.df_clientes['telefono'] = self.df_clientes['telefono'].fillna(0)
        # Convertir teléfono a entero ignorando decimales
        self.df_clientes['telefono'] = self.df_clientes['telefono'].astype(np.int64)

    def transformar_proveedores(self):
        # 1. Separar 'empresa_ciudad'
        self.df_proveedores[['empresa', 'ciudad']] = self.df_proveedores['empresa_ciudad'].str.split(' - ', expand=True)
        # 2. Eliminar columna original
        self.df_proveedores.drop(columns=['empresa_ciudad'], inplace=True)
        # 3. Llenar nulos
        self.df_proveedores['contacto'] = self.df_proveedores['contacto'].fillna('Desconocido')
        self.df_proveedores['email'] = self.df_proveedores['email'].fillna('Sin registro')
        self.df_proveedores['telefono'] = self.df_proveedores['telefono'].fillna(0)
        self.df_proveedores['telefono'] = self.df_proveedores['telefono'].astype(np.int64)

    def transformar_productos(self):
        # 1. Separar 'producto_categoria'
        self.df_productos[['nombre_producto', 'categoria']] = self.df_productos['producto_categoria'].str.split(' - ', expand=True)
        self.df_productos['nombre_producto'] = self.df_productos['nombre_producto'].str.title()
        self.df_productos['categoria'] = self.df_productos['categoria'].str.title()
        self.df_productos.drop(columns=['producto_categoria'], inplace=True)
        # 2. Limpiar precio (quitar '$' y convertir a numérico)
        self.df_productos['precio'] = self.df_productos['precio'].astype(str).str.replace('$', '').astype(float)
        # 3. Llenar nulos en stock y convertir a entero
        self.df_productos['stock'] = self.df_productos['stock'].fillna(0)
        self.df_productos['stock'] = self.df_productos['stock'].astype(int)

    def cargar_datos_limpios(self):
        """Exporta los DataFrames transformados a nuevos archivos CSV."""
        self.df_clientes.to_csv("parcial_2_clientes_limpios.csv", index=False)
        self.df_proveedores.to_csv("parcial_2_proveedores_limpios.csv", index=False)
        self.df_productos.to_csv("parcial_2_productos_limpios.csv", index=False)
        print("✅ Archivos limpios exportados exitosamente.")

    def procesar_todo(self):
        self.extraer_datos()
        self.transformar_clientes()
        self.transformar_proveedores()
        self.transformar_productos()
        self.cargar_datos_limpios()