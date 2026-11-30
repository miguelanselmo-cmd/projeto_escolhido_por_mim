import flet as ft
from src.model.projeto_model import ProjetoModel

def TotalizadorClienteView(pg: ft.Page):
    clientes = ProjetoModel.listar_clientes()

    resultado_texto = ft.Text(
        "Selecione um cliente para ver o total concluído.",
        size=18,
        weight=ft.FontWeight.BOLD,
        color="#381E38",
    )

    def calcular_total(e):
        cliente_selecionado = dropdown_clientes.value
        if cliente_selecionado:
            total = ProjetoModel.total_concluido_por_cliente(cliente_selecionado)
            resultado_texto.value = f"Total Concluído ({cliente_selecionado}): R$ {total:.2f}"
            pg.update()

    dropdown_clientes = ft.Dropdown(
        label="Selecione o Cliente",
        width=350,
        options=[ft.dropdown.Option(c) for c in clientes],
        on_change=calcular_total,
    )

    return ft.View(
        route="/totalizadorcliente",
        bgcolor="#EDE8E2",
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Text("Totalizador por Cliente", size=22, weight=ft.FontWeight.BOLD, color="#381E38"),
            ft.Text("Soma apenas dos projetos com status 'Concluído'", color="#381E38"),
            dropdown_clientes,
            ft.Container(
                bgcolor="white",
                padding=20,
                border_radius=10,
                margin=ft.margin.only(top=15),
                content=resultado_texto,
            ),
        ],
    )
