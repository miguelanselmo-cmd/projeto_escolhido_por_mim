import mysql.connector

class Conexao:
    def __init__(self):
        self.host = "localhost"
        self.user = "root"
        self.password = "root" 
        self.database = "freelancer_db"

    def conectar(self):
        try:
            conexao = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            cursor = conexao.cursor(dictionary=True)
            return conexao, cursor
        except Exception as erro:
            print(f"Erro ao conectar ao banco: {erro}")
            return None, None
