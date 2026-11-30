import flet as ft
from src.model.projeto_model import Projeto

class TotalizadorClienteView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__()
        self.pg = pg
        self.route = "/totalizadorcliente"
        self.bgcolor = "#381E38"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.usuario = pg.session.store.get("usuario_logado")
        self.lista_detalhes = []

        self.title = ft.Text(
            value="Totalizador por Cliente",
            size=25,
            weight=ft.FontWeight.BOLD,
            color="#E9EBE2"
        )

        clientes = Projeto.pegar_clientes(self.usuario)

        self.dropdown_clientes = ft.Dropdown(
            label="Selecione o Cliente",
            width=320,
            color="#381E38",
            label_style=ft.TextStyle(color="#381E38"),
            border_radius=20,
            border_width=2,
            border_color="#381E38",
            focused_border_color="#B5945B",
            options=[ft.dropdown.Option(c) for c in clientes],
            on_change=self.calcular_total
        )

        self.container_filtro = ft.Container(
            content=self.dropdown_clientes,
            bgcolor="#E9EBE2",
            width=380,
            border_radius=20,
            padding=15,
            alignment=ft.alignment.center
        )

        self.texto_total = ft.Text(
            value="Total Concluído: R$ 0,00",
            size=22,
            weight=ft.FontWeight.BOLD,
            color="#381E38"
        )

        self.container_resultado = ft.Container(
            content=self.texto_total,
            bgcolor="#B5945B",
            width=380,
            border_radius=20,
            padding=15,
            alignment=ft.alignment.center
        )

        self.coluna_projetos_cliente = ft.Column(
            controls=self.lista_detalhes,
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            width=450,
            spacing=8
        )

        self.controls = [
            self.title,
            self.container_filtro,
            self.container_resultado,
            self.coluna_projetos_cliente
        ]

    def calcular_total(self, e):
        cliente_selecionado = self.dropdown_clientes.value
        if not cliente_selecionado:
            return

        total, projetos = Projeto.total_concluido_por_cliente(self.usuario, cliente_selecionado)
        self.texto_total.value = f"Total Concluído: R$ {total:,.2f}"

        self.lista_detalhes.clear()
        for p in projetos:
            cor_status = "#12a102" if p["status"] == "Concluído" else "#a10202"
            item = ft.Container(
                content=ft.Row(
                    controls=[
                        ft.Text(f"{p['nome_projeto']}", weight=ft.FontWeight.BOLD, color="#381E38", expand=True),
                        ft.Text(f"R$ {float(p['valor']):,.2f}", color="#381E38"),
                        ft.Text(f"[{p['status']}]", weight=ft.FontWeight.BOLD, color=cor_status)
                    ]
                ),
                bgcolor="#E9EBE2",
                border_radius=12,
                padding=10
            )
            self.lista_detalhes.append(item)

        self.pg.update()
