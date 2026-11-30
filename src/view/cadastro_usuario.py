import flet as ft
from src.model.usuario_model import UsuarioModel

def CadastroUsuarioView(pg: ft.Page):
    nome = ft.TextField(label="Nome", width=320)
    email = ft.TextField(label="E-mail", width=320)
    senha = ft.TextField(label="Senha", password=True, can_reveal_password=True, width=320)
    mensagem = ft.Text(color="#381E38")

    def salvar_usuario(e):
        if not nome.value or not email.value or not senha.value:
            mensagem.value = "Preencha todos os campos."
            pg.update()
            return
        try:
            UsuarioModel.cadastrar(nome.value, email.value, senha.value)
            pg.navigate("/login")
        except Exception as erro:
            mensagem.value = f"Erro ao cadastrar: {erro}"
            pg.update()

    return ft.View(
        route="/cadastro",
        bgcolor="#EDE8E2",
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.Text("Cadastro de Freelancer", size=24, weight=ft.FontWeight.BOLD, color="#381E38"),
            nome,
            email,
            senha,
            ft.ElevatedButton("Cadastrar", bgcolor="#859458", color="white", width=320, on_click=salvar_usuario),
            ft.TextButton("Já tenho conta (Login)", on_click=lambda _: pg.navigate("/login")),
            mensagem,
        ],
    )
