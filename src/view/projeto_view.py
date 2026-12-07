import flet as ft
from src.model.projeto_model import Projeto

class ProjetoView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__()
        self.pg = pg
        self.route = "/projetos"
        self.bgcolor = "#F6F5F0"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.usuario = pg.session.store.get("usuario_logado")

        self.title = ft.Text(
            value="Cadastrar Projeto Freelancer",
            size=25,
            weight=ft.FontWeight.BOLD,
            color="#A3D9C9"
        )

        self.campo_nome = ft.TextField(
            label="Nome do Projeto",
            color="#C86D51",
            label_style=ft.TextStyle(color="#F6F5F0"),
            width=360,
            border_radius=20,
            border_width=2,
            border_color="#F6F5F0",
            focused_border_color="#C86D51"
        )

        self.campo_cliente = ft.TextField(
            label="Cliente",
            color="#C86D51",
            label_style=ft.TextStyle(color="#F6F5F0"),
            width=360,
            border_radius=20,
            border_width=2,
            border_color="#F6F5F0",
            focused_border_color="#C86D51"
        )

        self.campo_prazo = ft.TextField(
            label="Prazo de Entrega (ex: 15/12/2026)",
            color="#C86D51",
            label_style=ft.TextStyle(color="#F6F5F0"),
            width=360,
            border_radius=20,
            border_width=2,
            border_color="#F6F5F0",
            focused_border_color="#C86D51"
        )

        self.campo_valor = ft.TextField(
            label="Valor (R$)",
            color="#C86D51",
            label_style=ft.TextStyle(color="#F6F5F0"),
            width=360,
            border_radius=20,
            border_width=2,
            border_color="#F6F5F0",
            focused_border_color="#C86D51"
        )

        self.dropdown_status = ft.Dropdown(
            label="Status",
            value="Proposta",
            width=360,
            color="#C86D51",
            label_style=ft.TextStyle(color="#F6F5F0"),
            border_radius=20,
            border_width=2,
            border_color="#F6F5F0",
            focused_border_color="#C86D51",
            options=[
                ft.dropdown.Option("Proposta"),
                ft.dropdown.Option("Em Andamento"),
                ft.dropdown.Option("Concluído"),
            ]
        )

        self.btn_salvar = ft.Button(
            content="Incluir Projeto",
            bgcolor="#C86D51",
            color="#F6F5F0",
            width=360,
            on_click=self.cadastrar_projeto
        )

        self.container_cadastro = ft.Container(
            content=ft.Column(
                controls=[
                    self.campo_nome,
                    self.campo_cliente,
                    self.campo_prazo,
                    self.campo_valor,
                    self.dropdown_status,
                    self.btn_salvar
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=12
            ),
            bgcolor="#A3D9C9",
            width=420,
            border_radius=20,
            padding=20
        )

        self.controls = [
            self.title,
            self.container_cadastro
        ]

    def cadastrar_projeto(self, e):
        nome = self.campo_nome.value.strip()
        cliente = self.campo_cliente.value.strip()
        prazo = self.campo_prazo.value.strip()
        valor_str = self.campo_valor.value.strip().replace(",", ".")
        status = self.dropdown_status.value

        if not nome or not cliente or not prazo or not valor_str:
            self.pg.show_dialog(ft.SnackBar(content="Preencha todos os campos!", bgcolor="#a10202"))
            return

        try:
            valor = float(valor_str)
        except ValueError:
            self.pg.show_dialog(ft.SnackBar(content="Valor inválido! Digite apenas números.", bgcolor="#a10202"))
            return

        resultado = Projeto.adicionar(
            nome_projeto=nome,
            cliente=cliente,
            prazo_entrega=prazo,
            valor=valor,
            status=status,
            login=self.usuario
        )

        if resultado:
            self.pg.show_dialog(ft.SnackBar(content="Projeto incluído com sucesso!", bgcolor="#12a102"))
            self.campo_nome.value = ""
            self.campo_cliente.value = ""
            self.campo_prazo.value = ""
            self.campo_valor.value = ""
            self.dropdown_status.value = "Proposta"
            self.pg.update()
        else:
            self.pg.show_dialog(ft.SnackBar(content="Erro ao cadastrar projeto!", bgcolor="#a10202"))
