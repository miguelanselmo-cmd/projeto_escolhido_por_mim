import flet as ft
from src.model.usuario_model import Usuario

class CadastroUsuarioView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__()
        self.pg = pg
        self.route = "/cadastro"
        self.bgcolor = "#381E38"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.titulo = ft.Text(
            value="Criar Conta",
            size=26,
            weight=ft.FontWeight.BOLD,
            color="#E9EBE2"
        )

        self.campo_nome = ft.TextField(
            label="Nome Completo",
            color="#381E38",
            label_style=ft.TextStyle(color="#381E38"),
            width=320,
            border_radius=20,
            border_width=2,
            border_color="#381E38",
            focused_border_color="#B5945B"
        )

        self.campo_login = ft.TextField(
            label="Usuário (Login)",
            color="#381E38",
            label_style=ft.TextStyle(color="#381E38"),
            width=320,
            border_radius=20,
            border_width=2,
            border_color="#381E38",
            focused_border_color="#B5945B"
        )

        self.campo_senha = ft.TextField(
            label="Senha",
            password=True,
            can_reveal_password=True,
            color="#381E38",
            label_style=ft.TextStyle(color="#381E38"),
            width=320,
            border_radius=20,
            border_width=2,
            border_color="#381E38",
            focused_border_color="#B5945B"
        )

        self.btn_cadastrar = ft.Button(
            content="Cadastrar",
            bgcolor="#B5945B",
            color="#381E38",
            width=320,
            on_click=self.cadastrar_usuario
        )

        self.btn_voltar = ft.TextButton(
            content=ft.Text("Já tenho conta (Voltar)", color="#381E38"),
            on_click=lambda _: self.pg.navigate("/login")
        )

        self.container_cadastro = ft.Container(
            content=ft.Column(
                controls=[
                    self.campo_nome,
                    self.campo_login,
                    self.campo_senha,
                    self.btn_cadastrar,
                    self.btn_voltar
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=15
            ),
            bgcolor="#E9EBE2",
            width=380,
            border_radius=20,
            padding=25
        )

        self.controls = [
            self.titulo,
            self.container_cadastro
        ]

    def cadastrar_usuario(self, e):
        nome = self.campo_nome.value.strip()
        login = self.campo_login.value.strip()
        senha = self.campo_senha.value.strip()

        if not nome or not login or not senha:
            self.pg.show_dialog(ft.SnackBar(content="Preencha todos os campos!", bgcolor="#a10202"))
            return

        if Usuario.cadastrar(login, nome, senha):
            self.pg.show_dialog(ft.SnackBar(content="Usuário cadastrado com sucesso!", bgcolor="#12a102"))
            self.pg.navigate("/login")
        else:
            self.pg.show_dialog(ft.SnackBar(content="Erro ao cadastrar (login já existe)!", bgcolor="#a10202"))
