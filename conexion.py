import psycopg2

def conectar():
    conexion = psycopg2.connect(
        host="localhost",
        database="proyecto_poo",
        user="postgres",
        password="2005",
        port="5433"
    )  
    return conexion