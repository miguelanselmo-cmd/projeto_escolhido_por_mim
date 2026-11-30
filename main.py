import flet as ft
from src.view.cadastro_usuario import CadastroUsuarioView
from src.view.login_usuario_view import LoginUsuarioView
from src.view.principal_view import PrincipalView
from src.view.projeto_view import ProjetoView
from src.view.visualizar_projetos import VisualizarProjetosView
from src.view.totalizador_cliente import TotalizadorClienteView

def main(pg: ft.Page):
    pg.window.width = 900
    pg.window.height = 700
    pg.title = "Projetos de Freelancer"

    def navegacao(componente):
        item_clicado = componente.control.selected_index
        if item_clicado == 0:
            pg.navigate("/principal")
        elif item_clicado == 1:
            pg.navigate("/projetos")
        elif item_clicado == 2:
            pg.navigate("/visualizarprojetos")
        elif item_clicado == 3:
            pg.navigate("/totalizadorcliente")
        elif item_clicado == 4:
            pg.navigate("/login")

    barra_navegacao = ft.NavigationBar(
        bgcolor="#E9EBE2",
        indicator_color="#B5945B",
        destinations=[
            ft.NavigationBarDestination(
                icon=ft.Icon(ft.Icons.HOME, color="#381E38"),
                selected_icon=ft.Icon(ft.Icons.HOME, color="#381E38"),
                label="Início"
            ),
            ft.NavigationBarDestination(
                icon=ft.Icon(ft.Icons.ADD_CIRCLE_OUTLINE, color="#381E38"),
                selected_icon=ft.Icon(ft.Icons.ADD_CIRCLE_OUTLINE, color="#381E38"),
                label="Novo Projeto"
            ),
            ft.NavigationBarDestination(
                icon=ft.Icon(ft.Icons.LIST_ALT_ROUNDED, color="#381E38"),
                selected_icon=ft.Icon(ft.Icons.LIST_ALT_ROUNDED, color="#381E38"),
                label="Projetos"
            ),
            ft.NavigationBarDestination(
                icon=ft.Icon(ft.Icons.ATTACH_MONEY, color="#381E38"),
                selected_icon=ft.Icon(ft.Icons.ATTACH_MONEY, color="#381E38"),
                label="Totalizador"
            ),
            ft.NavigationBarDestination(
                icon=ft.Icon(ft.Icons.EXIT_TO_APP, color="#381E38"),
                selected_icon=ft.Icon(ft.Icons.EXIT_TO_APP, color="#381E38"),
                label="Sair"
            ),
        ],
        label_behavior=ft.NavigationBarLabelBehavior.ALWAYS_SHOW,
        on_change=navegacao,
        height=67
    )

    def roteamento(e=None):
        pg.views.clear()
        if pg.route == "/cadastro":
            tela_cadastro = CadastroUsuarioView(pg)
            pg.views.append(tela_cadastro)

        elif pg.route == "/login":
            tela_login = LoginUsuarioView(pg)
            pg.views.append(tela_login)

        elif pg.route == "/principal":
            tela_principal = PrincipalView(pg)
            tela_principal.navigation_bar = barra_navegacao
            pg.views.append(tela_principal)

        elif pg.route == "/projetos":
            tela_projetos = ProjetoView(pg)
            tela_projetos.navigation_bar = barra_navegacao
            pg.views.append(tela_projetos)

        elif pg.route == "/visualizarprojetos":
            tela_visualizar = VisualizarProjetosView(pg)
            tela_visualizar.navigation_bar = barra_navegacao
            pg.views.append(tela_visualizar)

        elif pg.route == "/totalizadorcliente":
            tela_totalizador = TotalizadorClienteView(pg)
            tela_totalizador.navigation_bar = barra_navegacao
            pg.views.append(tela_totalizador)

        pg.update()

    pg.on_route_change = roteamento
    roteamento()

    pg.navigate("/login")

ft.run(main)
