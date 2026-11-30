import flet as ft
from src.model.usuario_model import UsuarioModel

def LoginUsuarioView(pg: ft.Page):
    email = ft.TextField(label="E-mail", width=320)
    senha = ft.TextField(label="Senha", password=True, can_reveal_password=True, width=320)
    mensagem = ft.Text(color="red")

    def entrar(e):
        usuario = UsuarioModel.autenticar(email.value, senha.value)
        if usuario:
            pg.navigate("/principal")
        else:
            mensagem.value = "E-mail ou senha inválidos."
            pg.update()

    return ft.View(
        route="/login",
        bgcolor="#EDE8E2",
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.Text("Gestão de Projetos Freelancer", size=24, weight=ft.FontWeight.BOLD, color="#381E38"),
            email,
            senha,
            ft.ElevatedButton("Entrar", bgcolor="#859458", color="white", width=320, on_click=entrar),
            ft.TextButton("Criar conta", on_click=lambda _: pg.navigate("/cadastro")),
            mensagem,
        ],
    )
