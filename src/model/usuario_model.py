from src.database.conexao import Conexao

class Usuario:
    def __init__(self):
        pass

    @staticmethod
    def cadastrar(login: str, nome: str, senha: str) -> bool:
        conexao, cursor = Conexao().conectar()
        if conexao is None:
            return False
        try:
            cursor.execute(
                "INSERT INTO tb_usuarios (login, nome, senha) VALUES (%s, %s, %s);",
                [login, nome, senha]
            )
            conexao.commit()
            conexao.close()
            return True
        except Exception as erro:
            print(f"ERRO AO CADASTRAR USUÁRIO: {erro}")
            return False

    @staticmethod
    def logar(login: str, senha: str):
        conexao, cursor = Conexao().conectar()
        if conexao is None:
            return None
        try:
            cursor.execute(
                "SELECT login, nome FROM tb_usuarios WHERE login = %s AND senha = %s;",
                [login, senha]
            )
            usuario = cursor.fetchone()
            conexao.close()
            return usuario
        except Exception as erro:
            print(f"ERRO AO LOGAR: {erro}")
            return None
