from src.database.conexao import conectar

class ProjetoModel:
    @staticmethod
    def inserir(nome_projeto, cliente, prazo_entrega, valor, status):
        conn = conectar()
        cursor = conn.cursor()
        sql = """
            INSERT INTO projetos (nome_projeto, cliente, prazo_entrega, valor, status)
            VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (nome_projeto, cliente, prazo_entrega, valor, status))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def listar_todos():
        conn = conectar()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM projetos ORDER BY prazo_entrega ASC")
        dados = cursor.fetchall()
        cursor.close()
        conn.close()
        return dados

    @staticmethod
    def atualizar(id_projeto, nome_projeto, cliente, prazo_entrega, valor, status):
        conn = conectar()
        cursor = conn.cursor()
        sql = """
            UPDATE projetos
            SET nome_projeto = %s, cliente = %s, prazo_entrega = %s, valor = %s, status = %s
            WHERE id = %s
        """
        cursor.execute(sql, (nome_projeto, cliente, prazo_entrega, valor, status, id_projeto))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def excluir(id_projeto):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM projetos WHERE id = %s", (id_projeto,))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def listar_clientes():
        conn = conectar()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT DISTINCT cliente FROM projetos ORDER BY cliente ASC")
        clientes = [row["cliente"] for row in cursor.fetchall()]
        cursor.close()
        conn.close()
        return clientes

    @staticmethod
    def total_concluido_por_cliente(cliente):
        conn = conectar()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT COALESCE(SUM(valor), 0) AS total
            FROM projetos
            WHERE cliente = %s AND status = 'Concluído'
        """
        cursor.execute(sql, (cliente,))
        resultado = cursor.fetchone()
        cursor.close()
        conn.close()
        return float(resultado["total"])
