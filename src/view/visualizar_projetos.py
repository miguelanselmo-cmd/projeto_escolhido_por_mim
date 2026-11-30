import flet as ft
from src.model.projeto_model import Projeto

class VisualizarProjetosView(ft.View):
    def __init__(self, pg: ft.Page):
        super().__init__()
        self.pg = pg
        self.route = "/visualizarprojetos"
        self.bgcolor = "#381E38"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.usuario = pg.session.store.get("usuario_logado")
        self.lista_projetos = []

        self.title = ft.Text(
            value="Projetos Cadastrados",
            size=25,
            weight=ft.FontWeight.BOLD,
            color="#E9EBE2"
        )

        self.sub_frame = ft.Text(
            value="Altere os dados ou status e clique no ícone de salvar, ou exclua o projeto:",
            size=14,
            color="#B5945B"
        )

        self.coluna_lista = ft.Column(
            controls=self.lista_projetos,
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            width=900,
            spacing=12
        )

        self.controls = [
            self.title,
            self.sub_frame,
            self.coluna_lista
        ]

        self.atualizar_lista()

    def atualizar_lista(self):
        self.lista_projetos.clear()
        projetos = Projeto.pegar(self.usuario)

        for proj in projetos:
            id_proj = proj["id_projeto"]

            txt_nome = ft.TextField(
                label="Projeto",
                value=proj["nome_projeto"],
                width=160,
                color="#381E38",
                label_style=ft.TextStyle(color="#381E38"),
                border_color="#381E38",
                focused_border_color="#B5945B"
            )

            txt_cliente = ft.TextField(
                label="Cliente",
                value=proj["cliente"],
                width=130,
                color="#381E38",
                label_style=ft.TextStyle(color="#381E38"),
                border_color="#381E38",
                focused_border_color="#B5945B"
            )

            txt_prazo = ft.TextField(
                label="Prazo",
                value=proj["prazo_entrega"],
                width=110,
                color="#381E38",
                label_style=ft.TextStyle(color="#381E38"),
                border_color="#381E38",
                focused_border_color="#B5945B"
            )

            txt_valor = ft.TextField(
                label="Valor (R$)",
                value=str(proj["valor"]),
                width=100,
                color="#381E38",
                label_style=ft.TextStyle(color="#381E38"),
                border_color="#381E38",
                focused_border_color="#B5945B"
            )

            dd_status = ft.Dropdown(
                label="Status",
                value=proj["status"],
                width=190,
                color="#381E38",
                label_style=ft.TextStyle(color="#381E38"),
                border_color="#381E38",
                focused_border_color="#B5945B",
                options=[
                    ft.dropdown.Option("Proposta"),
                    ft.dropdown.Option("Em Andamento"),
                    ft.dropdown.Option("Concluído"),
                ]
            )

            btn_salvar_edicao = ft.IconButton(
                icon=ft.Icons.SAVE,
                bgcolor="#B5945B",
                icon_color="#381E38",
                tooltip="Salvar alterações",
                on_click=lambda e, pid=id_proj, n=txt_nome, c=txt_cliente, p=txt_prazo, v=txt_valor, s=dd_status: self.editar_projeto(pid, n, c, p, v, s)
            )

            btn_excluir = ft.IconButton(
                icon=ft.Icons.DELETE_FOREVER,
                bgcolor="#a10202",
                icon_color="#E9EBE2",
                tooltip="Excluir projeto",
                key=id_proj,
                on_click=self.excluir_projeto
            )

            card = ft.Container(
                content=ft.Row(
                    controls=[
                        txt_nome,
                        txt_cliente,
                        txt_prazo,
                        txt_valor,
                        dd_status,
                        btn_salvar_edicao,
                        btn_excluir
                    ],
                    wrap=True,
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                bgcolor="#E9EBE2",
                border_radius=15,
                padding=10
            )
            self.lista_projetos.append(card)

        self.pg.update()

    def editar_projeto(self, id_projeto, txt_nome, txt_cliente, txt_prazo, txt_valor, dd_status):
        try:
            valor = float(txt_valor.value.strip().replace(",", "."))
        except ValueError:
            self.pg.show_dialog(ft.SnackBar(content="Valor inválido!", bgcolor="#a10202"))
            return

        sucesso = Projeto.atualizar(
            id_projeto=id_projeto,
            nome_projeto=txt_nome.value.strip(),
            cliente=txt_cliente.value.strip(),
            prazo_entrega=txt_prazo.value.strip(),
            valor=valor,
            status=dd_status.value
        )

        if sucesso:
            self.pg.show_dialog(ft.SnackBar(content="Projeto atualizado com sucesso!", bgcolor="#12a102"))
            self.atualizar_lista()
        else:
            self.pg.show_dialog(ft.SnackBar(content="Erro ao atualizar projeto!", bgcolor="#a10202"))

    def excluir_projeto(self, e):
        id_projeto = e.control.key
        if Projeto.excluir(id_projeto):
            self.pg.show_dialog(ft.SnackBar(content="Projeto excluído com sucesso!", bgcolor="#12a102"))
            self.atualizar_lista()
        else:
            self.pg.show_dialog(ft.SnackBar(content="Erro ao excluir projeto!", bgcolor="#a10202"))
