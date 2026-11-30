import flet as ft

def PrincipalView(pg: ft.Page):
    return ft.View(
        route="/principal",
        bgcolor="#EDE8E2",
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.Icon(ft.Icons.WORK_OUTLINE, size=64, color="#381E38"),
            ft.Text("Painel de Projetos de Freelancer", size=24, weight=ft.FontWeight.BOLD, color="#381E38"),
            ft.Text("Use a barra inferior para cadastrar projetos, gerenciar status ou ver o totalizador.", color="#381E38"),
        ],
    )
