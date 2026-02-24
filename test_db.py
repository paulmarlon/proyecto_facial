import mysql.connector

try:
    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password=""
    )
    print("¡Excelente Paul! Python y MariaDB se entienden perfectamente.")
except Exception as e:
    print(f"Hubo un detalle: {e}")