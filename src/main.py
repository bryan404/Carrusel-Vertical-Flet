from dataclasses import field
import json
import threading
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
    def __init__(self, title, index):
        super().__init__()
        self.width = 700
        self.height = 200 
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = 20
        self.padding = 20
        
        # Posicionamiento absoluto
        self.left = 0
        self.top = 0 
        
        # Animaciones
        self.animate_scale = ft.Animation(400, ft.AnimationCurve.DECELERATE)
        self.animate_opacity = ft.Animation(400, ft.AnimationCurve.DECELERATE)
        self.animate_position = ft.Animation(400, ft.AnimationCurve.DECELERATE)
        
        self.scale = 0.75
        self.opacity = 0.40
        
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
        # Mantenemos tu llamada original a los datos locales
        self.obtenerDatos() 

    def obtenerDatos(self):
        self.content.controls[0].src = "src/contenido/hq720.avif"
        self.content.controls[1].controls[1].controls[0].src = "src/contenido/channels4_profile.jpg"
        try:
            with open("src/contenido/data.json", "r") as f:
                data = json.load(f)
                self.content.controls[1].controls[0].value = data["Usuario"][0]["Titulo"]
                self.content.controls[1].controls[1].controls[1].value = data["Usuario"][0]["Canal"]
                self.content.controls[1].controls[2].controls[0].value = data["Usuario"][0]["Visitas"]
                self.content.controls[1].controls[2].controls[2].value = data["Usuario"][0]["Tiempo"]
        except FileNotFoundError:
            pass # Previene caídas si aún no existe el archivo

def main(page: ft.Page):
    page.title = "Youtube Card Carousel"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.bgcolor = ft.Colors.BLUE_GREY_900

    CARDS_COUNT = 10
    ITEM_HEIGHT = 180 # 200 de altura + 10 de espaciado visual
    CENTER_OFFSET = 210 # Centro del Stack

    cards_list = []
    
    for i in range(CARDS_COUNT):
        c = YTCard(title=f"Video Increíble {i+1}", index=i)
        if i == 0:
            c.scale = 1.0
            c.opacity = 1.0
            c.top = CENTER_OFFSET
        else:
            c.top = (i * ITEM_HEIGHT) + CENTER_OFFSET
        cards_list.append(c)

    current_index = 0
    is_animating = False # Mutex para bloquear el scroll

    def unlock_scroll():
        nonlocal is_animating
        is_animating = False

    def move_carousel(direction):
        nonlocal current_index, is_animating
        
        if is_animating:
            return
            
        new_index = current_index + direction
        
        if new_index < 0 or new_index >= len(cards_list):
            return
            
        is_animating = True
        current_index = new_index

        for i, card in enumerate(cards_list):
            card.top = (i - current_index) * ITEM_HEIGHT + CENTER_OFFSET
            
            if i == current_index:
                card.scale = 1.0
                card.opacity = 1.0
            else:
                card.scale = 0.75
                card.opacity = 0.40
            card.update()

        # Desbloqueamos el candado después de los 400ms de la animación
        threading.Timer(0.4, unlock_scroll).start()

    def handle_gesture(e):
        # Para rueda del ratón
        if isinstance(e, ft.ScrollEvent):
            if e.scroll_delta_y > 0:
                move_carousel(1)
            elif e.scroll_delta_y < 0:
                move_carousel(-1)
        # Para gestos táctiles con la API de Flet moderna
        elif isinstance(e, ft.DragUpdateEvent):
            # primary_delta devuelve None si no hay movimiento principal registrado,
            # lo validamos antes de evaluar.
            if e.primary_delta is not None:
                if e.primary_delta < -5:
                    move_carousel(1)
                elif e.primary_delta > 5:
                    move_carousel(-1)

    carousel_stack = ft.Stack(
        controls=cards_list,
        width=750,
        height=ITEM_HEIGHT * 3, 
        clip_behavior=ft.ClipBehavior.HARD_EDGE
    )

    detector = ft.GestureDetector(
        content=carousel_stack,
        on_scroll=handle_gesture,
        on_vertical_drag_update=handle_gesture,
    )

    page.add(detector)

# Uso de la función moderna de inicialización
ft.run(main)