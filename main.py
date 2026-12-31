import flet as ft

def main(page: ft.Page):
    page.title = "تطبيقي الأول"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    text = ft.Text("أهلاً بيك في تطبيقي 👋", size=24)

    def button_clicked(e):
        text.value = "برافو! ضغطت الزر 🎉"
        page.update()

    button = ft.Button(content="اضغط هنا", on_click=button_clicked)

    page.add(text, button)

ft.run(main)
