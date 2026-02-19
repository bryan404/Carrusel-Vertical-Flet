from dataclasses import field
import json

import flet as ft


@ft.control
class CalcButton(ft.Button):
    expand: int = field(default_factory=lambda: 1)


@ft.control
class DigitButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_24
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class YTCard(ft.Container):
    def init(self):
        self.width = 750
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = ft.BorderRadius.all(20)
        self.padding = 20
        
        self.content = ft.Row(
            spacing=15,
            controls=[
                ft.Image(src="", width=self.width - 490,  border_radius=ft.BorderRadius.all(20)),
                ft.Column(
                    controls=[
                        ft.Text("Titulo", size=20, weight=ft.FontWeight.BOLD, max_lines=2, width=self.width - 320),
                        ft.Row(
                            spacing=5,
                            controls=[
                                ft.Image(src="", width=30, height=30, border_radius=ft.BorderRadius.all(20)),
                                ft.Text("Nombre canal", size=16, color=ft.Colors.WHITE_70),
                            ]
                            ),
                        ft.Row(
                            spacing=5,
                            controls=[
                                ft.Text("1.2M views", size=16, color=ft.Colors.WHITE_70),
                                ft.Text("•", size=16, color=ft.Colors.WHITE_70),
                                ft.Text("2 days ago", size=16, color=ft.Colors.WHITE_70)
                            ]
                        )
                    ]
                ),
            ]
        )
        self.obtenerDatos()

    def obtenerDatos(self):
        # Leer imagen y actualizar el thumbnail del video
        self.content.controls[0].src = "src/contenido/hq720.avif"
        # Leer imágen y actualizar el canal del video
        self.content.controls[1].controls[1].controls[0].src = "src/contenido/channels4_profile.jpg"
        # Leer Json en la carpeta contenido y actualizar los datos del video
        with open("src/contenido/data.json", "r") as f:
            data = json.load(f)
            self.content.controls[1].controls[0].value = data["Usuario"][0]["Titulo"]
            self.content.controls[1].controls[1].controls[1].value = data["Usuario"][0]["Canal"]
            self.content.controls[1].controls[2].controls[0].value = data["Usuario"][0]["Visitas"]
            self.content.controls[1].controls[2].controls[2].value = data["Usuario"][0]["Tiempo"]



def main(page: ft.Page):
    page.title = "Youtube Card"

    # create application instance
    ytCard = YTCard()
    # Centrar el contenido de la página
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    # Centrar vertical
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    # add application's root control to the page
    page.add(ytCard)


ft.run(main)