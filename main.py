from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView

class ShineAI(App):
    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=10,
            spacing=10
        )

        root.add_widget(Label(
            text="SHINE AI 7.0",
            font_size=26,
            color=(0.7, 0.5, 1, 1),
            size_hint_y=None,
            height=60
        ))

        self.chat = Label(
            text="မင်္ဂလာပါ။ SHINE AI ပါ။",
            color=(1, 1, 1, 1),
            size_hint_y=None,
            halign="left",
            valign="top"
        )

        self.chat.bind(
            texture_size=lambda obj, size:
            setattr(obj, "height", size[1])
        )

        scroll = ScrollView()
        scroll.add_widget(self.chat)
        root.add_widget(scroll)

        self.entry = TextInput(
            hint_text="စာရိုက်ပါ...",
            multiline=False,
            size_hint_y=None,
            height=50
        )
        root.add_widget(self.entry)

        btn = Button(
            text="SEND",
            size_hint_y=None,
            height=50
        )
        btn.bind(on_press=self.send)
        root.add_widget(btn)

        return root

    def send(self, instance):
        msg = self.entry.text.strip()
        if msg:
            self.chat.text += (
                "\n\nYou: " + msg +
                "\nSHINE AI: မင်္ဂလာပါ။"
            )
            self.entry.text = ""

ShineAI().run()
