import flet as ft

def main(page: ft.Page):
    page.title = "تطبيقي"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    counter = ft.Text("0", size=50, weight=ft.FontWeight.BOLD)

    def add(e):
        counter.value = str(int(counter.value) + 1)
        page.update()

    page.add(
        ft.Text("أهلاً بيك في تطبيقي", size=24),
        counter,
        ft.ElevatedButton("اضغط هنا", on_click=add),
    )

ft.run(main)
