import flet as ft


def main(page: ft.Page):
    page.title = "Greeting App"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 30

    name_field = ft.TextField(
        label="Enter your name",
        hint_text="Your name",
        width=320,
    )
    greeting_text = ft.Text("", size=20)

    def greet_me(_):
        name = name_field.value.strip() if name_field.value else ""
        greeting_text.value = f"Hello, {name}!" if name else "Hello!"
        page.update()

    greet_button = ft.Button(
        content="Greet Me",
        on_click=greet_me,
    )

    page.add(
        ft.Column(
            controls=[
                ft.Text("Greeting App", size=28, weight=ft.FontWeight.BOLD),
                name_field,
                greet_button,
                greeting_text,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=18,
        )
    )


if __name__ == "__main__":
    ft.run(main)
