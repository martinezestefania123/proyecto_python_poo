from conexion import conectar

try:
    conexion = conectar()
    print("Conexión exitosa a PostgreSQL")
    conexion.close()

except Exception as e:
    print("Error al conectar:", e)