import flet as ft
from src.model.projeto_model import ProjetoModel

def ProjetosView(pg: ft.Page):
    nome_projeto = ft.TextField(label="Nome do Projeto", width=350)
    cliente = ft.TextField(label="Cliente", width=350)
    prazo_entrega = ft.TextField(label="Prazo de Entrega (AAAA-MM-DD)", width=350)
    valor = ft.TextField(label="Valor (R$)", keyboard_type=ft.KeyboardType.NUMBER, width=350)
    status = ft.Dropdown(
        label="Status",
        width=350,
        value="Proposta",
        options=[
            ft.dropdown.Option("Proposta"),
            ft.dropdown.Option("Em Andamento"),
            ft.dropdown.Option("Concluído"),
        ],
    )
    mensagem = ft.Text(color="#381E38")

    def salvar_projeto(e):
        if not nome_projeto.value or not cliente.value or not prazo_entrega.value or not valor.value:
            mensagem.value = "Preencha todos os campos."
            pg.update()
            return
        try:
            valor_float = float(valor.value.replace(",", "."))
            ProjetoModel.inserir(
                nome_projeto.value,
                cliente.value,
                prazo_entrega.value,
                valor_float,
                status.value,
            )
            nome_projeto.value = ""
            cliente.value = ""
            prazo_entrega.value = ""
            valor.value = ""
            status.value = "Proposta"
            mensagem.value = "Projeto cadastrado com sucesso!"
        except Exception as erro:
            mensagem.value = f"Erro ao salvar projeto: {erro}"
        pg.update()

    return ft.View(
        route="/projetos",
        bgcolor="#EDE8E2",
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        controls=[
            ft.Text("Novo Projeto", size=22, weight=ft.FontWeight.BOLD, color="#381E38"),
            nome_projeto,
            cliente,
            prazo_entrega,
            valor,
            status,
            ft.ElevatedButton("Salvar Projeto", bgcolor="#859458", color="white", width=350, on_click=salvar_projeto),
            mensagem,
        ],
    )
