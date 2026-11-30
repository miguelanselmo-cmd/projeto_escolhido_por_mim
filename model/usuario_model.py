from src.database.conexao import conectar

class UsuarioModel:
    @staticmethod
    def cadastrar(nome, email, senha):
        conn = conectar()
        cursor = conn.cursor()
        sql = "INSERT INTO usuarios (nome, email, senha) VALUES (%s, %s, %s)"
        cursor.execute(sql, (nome, email, senha))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def autenticar(email, senha):
        conn = conectar()
        cursor = conn.cursor(dictionary=True)
        sql = "SELECT * FROM usuarios WHERE email = %s AND senha = %s"
        cursor.execute(sql, (email, senha))
        usuario = cursor.fetchone()
        cursor.close()
        conn.close()
        return usuario
