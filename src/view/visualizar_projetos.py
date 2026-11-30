import flet as ft
from src.model.projeto_model import ProjetoModel

def VisualizarProjetosView(pg: ft.Page):
    lista_projetos = ft.Column(spacing=10, scroll=ft.ScrollMode.AUTO)

    def abrir_edicao(projeto):
        edit_nome = ft.TextField(label="Nome do Projeto", value=projeto["nome_projeto"])
        edit_cliente = ft.TextField(label="Cliente", value=projeto["cliente"])
        edit_prazo = ft.TextField(label="Prazo (AAAA-MM-DD)", value=str(projeto["prazo_entrega"]))
        edit_valor = ft.TextField(label="Valor (R$)", value=str(projeto["valor"]))
        edit_status = ft.Dropdown(
            label="Status",
            value=projeto["status"],
            options=[
                ft.dropdown.Option("Proposta"),
                ft.dropdown.Option("Em Andamento"),
                ft.dropdown.Option("Concluído"),
            ],
        )

        def confirmar_edicao(e):
            ProjetoModel.atualizar(
                projeto["id"],
                edit_nome.value,
                edit_cliente.value,
                edit_prazo.value,
                float(edit_valor.value.replace(",", ".")),
                edit_status.value,
            )
            pg.close(dialogo)
            carregar_projetos()

        dialogo = ft.AlertDialog(
            title=ft.Text("Editar Projeto"),
            content=ft.Column([edit_nome, edit_cliente, edit_prazo, edit_valor, edit_status], tight=True),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda _: pg.close(dialogo)),
                ft.ElevatedButton("Salvar", bgcolor="#859458", color="white", on_click=confirmar_edicao),
            ],
        )
        pg.open(dialogo)

    def deletar_projeto(id_projeto):
        ProjetoModel.excluir(id_projeto)
        carregar_projetos()

    def carregar_projetos():
        lista_projetos.controls.clear()
        projetos = ProjetoModel.listar_todos()

        if not projetos:
            lista_projetos.controls.append(ft.Text("Nenhum projeto cadastrado.", color="#381E38"))
        else:
            for p in projetos:
                card = ft.Container(
                    bgcolor="white",
                    padding=15,
                    border_radius=10,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Column(
                                spacing=4,
                                controls=[
                                    ft.Text(p["nome_projeto"], size=16, weight=ft.FontWeight.BOLD, color="#381E38"),
                                    ft.Text(f"Cliente: {p['cliente']} | Prazo: {p['prazo_entrega']}", color="#381E38"),
                                    ft.Text(f"Valor: R$ {float(p['valor']):.2f} | Status: {p['status']}", weight=ft.FontWeight.W_600, color="#859458"),
                                ],
                            ),
                            ft.Row(
                                controls=[
                                    ft.IconButton(
                                        icon=ft.Icons.EDIT,
                                        icon_color="#381E38",
                                        on_click=lambda e, proj=p: abrir_edicao(proj),
                                    ),
                                    ft.IconButton(
                                        icon=ft.Icons.DELETE,
                                        icon_color="red",
                                        on_click=lambda e, pid=p["id"]: deletar_projeto(pid),
                                    ),
                                ]
                            ),
                        ],
                    ),
                )
                lista_projetos.controls.append(card)
        pg.update()

    carregar_projetos()

    return ft.View(
        route="/visualizarprojetos",
        bgcolor="#EDE8E2",
        scroll=ft.ScrollMode.AUTO,
        controls=[
            ft.Text("Meus Projetos", size=22, weight=ft.FontWeight.BOLD, color="#381E38"),
            lista_projetos,
        ],
    )
