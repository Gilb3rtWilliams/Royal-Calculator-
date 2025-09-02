from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


class MainApp(App):
    def build(self):
        self.icon = "calc.png"
        self.operators = ["/", "*", "+", "-"]
        self.last_was_operator = False
        self.last_button = None

        main_layout = BoxLayout(orientation="vertical")
        
        # Display box
        self.solution = TextInput(
            background_color="black",
            foreground_color="white",
            font_size=55,
            halign="right",
            multiline=False
        )
        main_layout.add_widget(self.solution)

        # Buttons layout
        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            [".", "0", "C", "+"],
            ["⌫", "="],  # Added backspace and equals
        ]

        for row in buttons:
            h_layout = BoxLayout()
            for label in row:
                button = Button(
                    text=label,
                    font_size=32,
                    background_color="grey",
                    pos_hint={"center_x": 0.5, "center_y": 0.5}
                )
                if label == "=":
                    button.bind(on_press=self.on_solution)
                elif label == "C":
                    button.bind(on_press=self.on_clear)
                elif label == "⌫":
                    button.bind(on_press=self.on_backspace)
                else:
                    button.bind(on_press=self.on_button_press)
                h_layout.add_widget(button)
            main_layout.add_widget(h_layout)

        return main_layout

    def on_button_press(self, instance):
        current = self.solution.text
        button_text = instance.text

        if current and (
            self.last_was_operator and button_text in self.operators
        ):
            return
        elif current == "" and button_text in self.operators:
            return
        else:
            new_text = current + button_text
            self.solution.text = new_text

        self.last_button = button_text
        self.last_was_operator = self.last_button in self.operators

    def on_solution(self, instance):
        text = self.solution.text
        if text:
            try:
                solution = str(eval(self.solution.text))
                self.solution.text = solution
            except Exception:
                self.solution.text = "Error"

    def on_clear(self, instance):
        """Clear all text"""
        self.solution.text = ""

    def on_backspace(self, instance):
        """Remove last character"""
        self.solution.text = self.solution.text[:-1]


if __name__ == "__main__":
    app = MainApp()
    app.run()
