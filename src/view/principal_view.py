import flet as ft
from src.model.projeto_model import Projeto

class PrincipalView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__()
        self.pg = pg
        self.route = "/principal"
        self.bgcolor = "#F6F5F0"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.usuario = pg.session.store.get("usuario_logado")

        projetos = Projeto.pegar(self.usuario)
        total_projetos = len(projetos)
        concluidos = [p for p in projetos if p["status"] == "Concluído"]
        valor_concluido = sum(float(p["valor"]) for p in concluidos)

        self.titulo = ft.Text(
            value=f"Bem-vindo, {self.usuario}!",
            size=26,
            weight=ft.FontWeight.BOLD,
            color="#A3D9C9"
        )

        self.subtitulo = ft.Text(
            value="Faturamento da Freelancer",
            size=16,
            color="#C86D51"
        )

        self.card_resumo = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(f"Total de Projetos Cadastrados: {total_projetos}", size=18, weight=ft.FontWeight.BOLD, color="#C86D51"),
                    ft.Text(f"Projetos Concluídos: {len(concluidos)}", size=18, weight=ft.FontWeight.BOLD, color="#C86D51"),
                    ft.Text(f"Faturamento Concluído: R$ {valor_concluido:,.2f}", size=23, weight=ft.FontWeight.BOLD, color="#207c16" 
                            if valor_concluido >= 0 
                                else "#D32F2F"),
                ],
                spacing=12
            ),
            bgcolor="#A3D9C9",
            width=450,
            border_radius=20,
            padding=25
        )

        self.controls = [
            self.titulo,
            self.subtitulo,
            self.card_resumo]
