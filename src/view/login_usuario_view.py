import flet as ft
from src.model.usuario_model import Usuario

class LoginUsuarioView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__()
        self.pg = pg
        self.route = "/login"
        self.bgcolor = "#381E38"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.titulo = ft.Text(
            value="Freelancer Manager - Login",
            size=26,
            weight=ft.FontWeight.BOLD,
            color="#E9EBE2"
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

        self.btn_entrar = ft.Button(
            content="Entrar",
            bgcolor="#B5945B",
            color="#381E38",
            width=320,
            on_click=self.fazer_login
        )

        self.btn_ir_cadastro = ft.TextButton(
            content=ft.Text("Não tem conta? Cadastre-se", color="#381E38"),
            on_click=lambda _: self.pg.navigate("/cadastro")
        )

        self.container_login = ft.Container(
            content=ft.Column(
                controls=[
                    self.campo_login,
                    self.campo_senha,
                    self.btn_entrar,
                    self.btn_ir_cadastro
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
            self.container_login
        ]

    def fazer_login(self, e):
        login = self.campo_login.value.strip()
        senha = self.campo_senha.value.strip()

        if not login or not senha:
            self.pg.show_dialog(ft.SnackBar(content="Preencha todos os campos!", bgcolor="#a10202"))
            return

        usuario = Usuario.logar(login, senha)
        if usuario:
            self.pg.session.store.set("usuario_logado", usuario["login"])
            self.pg.navigate("/principal")
        else:
            self.pg.show_dialog(ft.SnackBar(content="Login ou senha inválidos!", bgcolor="#a10202"))
