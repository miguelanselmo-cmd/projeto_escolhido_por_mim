from src.database.conexao import Conexao

class Projeto:
    def __init__(self):
        pass

    @staticmethod
    def adicionar(nome_projeto: str, cliente: str, prazo_entrega: str, valor: float, status: str, login: str) -> int:
        conexao, cursor = Conexao().conectar()

        if conexao is None:
            print("Erro ao tentar conectar na tb_projetos!")
            return None

        try:
            cursor.execute("""
                INSERT INTO tb_projetos (nome_projeto, cliente, prazo_entrega, valor, status, login)
                VALUES (%s, %s, %s, %s, %s, %s);
            """, [nome_projeto, cliente, prazo_entrega, valor, status, login])
            id_projeto = cursor.lastrowid
            conexao.commit()
            conexao.close()
            return id_projeto
        except Exception as erro:
            print(f"ERRO AO ADICIONAR PROJETO: {erro}")
            return None

    @staticmethod
    def atualizar(id_projeto: int, nome_projeto: str, cliente: str, prazo_entrega: str, valor: float, status: str) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao conectar")
            return False

        try:
            cursor.execute("""
                UPDATE tb_projetos
                SET nome_projeto = %s, cliente = %s, prazo_entrega = %s, valor = %s, status = %s
                WHERE id_projeto = %s;
            """, [nome_projeto, cliente, prazo_entrega, valor, status, id_projeto])
            conexao.commit()
            conexao.close()
            return True
        except Exception as erro:
            print(f"Erro ao atualizar projeto: {erro}")
            return False

    @staticmethod
    def excluir(id_projeto: int) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao conectar")
            return False

        try:
            cursor.execute("""
                DELETE FROM tb_projetos
                WHERE id_projeto = %s;
            """, [id_projeto])
            conexao.commit()
            conexao.close()
            return True
        except Exception as erro:
            print(f"Erro ao excluir projeto: {erro}")
            return False

    @staticmethod
    def pegar(login: str) -> list:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao conectar")
            return []

        try:
            cursor.execute("""
                SELECT id_projeto, nome_projeto, cliente, prazo_entrega, valor, status, login
                FROM tb_projetos
                WHERE login = %s
                ORDER BY id_projeto DESC;
            """, [login])
            pegador = cursor.fetchall()
            conexao.close()
            return pegador if pegador else []
        except Exception as erro:
            print(f"Erro ao recuperar projetos: {erro}")
            return []

    @staticmethod
    def pegar_clientes(login: str) -> list:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            return []

        try:
            cursor.execute("""
                SELECT DISTINCT cliente
                FROM tb_projetos
                WHERE login = %s
                ORDER BY cliente ASC;
            """, [login])
            resultados = cursor.fetchall()
            conexao.close()
            return [row["cliente"] for row in resultados] if resultados else []
        except Exception as erro:
            print(f"Erro ao recuperar clientes: {erro}")
            return []

    @staticmethod
    def total_concluido_por_cliente(login: str, cliente: str):
        conexao, cursor = Conexao().conectar()
        if not conexao:
            return 0.0, []

        try:
            cursor.execute("""
                SELECT COALESCE(SUM(valor), 0) AS total
                FROM tb_projetos
                WHERE login = %s AND cliente = %s AND status = 'Concluído';
            """, [login, cliente])
            res_total = cursor.fetchone()
            total = float(res_total["total"]) if res_total else 0.0

            cursor.execute("""
                SELECT id_projeto, nome_projeto, prazo_entrega, valor, status
                FROM tb_projetos
                WHERE login = %s AND cliente = %s
                ORDER BY id_projeto DESC;
            """, [login, cliente])
            projetos = cursor.fetchall()
            conexao.close()
            return total, (projetos if projetos else [])
        except Exception as erro:
            print(f"Erro ao calcular totalizador: {erro}")
            return 0.0, []
