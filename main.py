from ETL_Cafeteria import ETLCafeteria
from Database_Manager import DatabaseManager

def main():
    print("--- INICIANDO SISTEMA BI CAFETERÍA ---")
    
    # 1. Proceso de Limpieza (Pandas)
    print("\n[1] Ejecutando ETL...")
    etl = ETLCafeteria()
    etl.procesar_todo()

    # 2. Migración y Esquema DB (SQLite)
    print("\n[2] Inicializando Base de Datos...")
    db = DatabaseManager()
    db.inicializar_esquema()
    db.poblar_tablas_desde_csv()

    # 3. Operaciones CRUD (Arquitectura DB)
    print("\n[3] Probando CRUD en la tabla 'ventas'...")
    
    # INSERT
    db.insert_venta(id_cliente=101, id_producto=1, cantidad=2, fecha_venta='2026-04-15')
    db.insert_venta(id_cliente=102, id_producto=5, cantidad=1, fecha_venta='2026-04-15')
    
    # SELECT con JOIN
    print("\n=== Registro de Ventas (SELECT con JOIN) ===")
    df_ventas = db.select_ventas_join()
    print(df_ventas)

    # UPDATE
    db.update_venta(id_venta=1, nueva_cantidad=5)
    
    # DELETE
    db.delete_venta(id_venta=2)

    # SELECT Final para verificar cambios
    print("\n=== Ventas tras UPDATE y DELETE ===")
    print(db.select_ventas_join())

    # Cerrar la base de datos de manera segura
    db.cerrar_conexion()
    print("\n--- PROCESO FINALIZADO CON ÉXITO ---")

if __name__ == "__main__":
    main()