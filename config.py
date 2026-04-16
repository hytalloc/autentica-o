import mysql.connector

def get_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",          
            password="AQUI_VAI_A_SUA_SENHA", # <--- Verifique se essa senha é a mesma do Workbench
            database="sistema_autenticacao" 
        )
        return conn
    except mysql.connector.Error as err:
        print(f"Erro de conexão: {err}")
        return None