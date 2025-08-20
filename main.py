from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class WelcomeApp(App):
    def build(self):
        # LAYOUT
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        # TITULO FIXO
        self.title_label = Label(
            text="Boas Vindas",
            font_size=25,
            bold=True,
            size_hint=(1, 0.2),
            halign="center",
            valign="middle"
        )
        self.title_label.bind(size=self.title_label.setter('text_size'))
        layout.add_widget(self.title_label)

        # ENTRADA DE NOME
        self.text_input_nome = TextInput(
            hint_text="digite seu nome",
            font_size=18,
            size_hint=(1, 0.15),
            multiline=False
        )
        layout.add_widget(self.text_input_nome)

        # ENTRADA DE IDADE
        self.text_input_idade = TextInput(
            hint_text="digite sua idade",
            font_size=18,
            size_hint=(1, 0.15),
            multiline=False,
            input_filter="int"  # permite apenas números
        )
        layout.add_widget(self.text_input_idade)

        # BOTAO
        self.button = Button(
            text="enviar",
            font_size=18,
            size_hint=(1, 0.2),
            background_color=(0, 0.5, 1, 1),
            color=(1, 1, 1, 1)
        )
        self.button.bind(on_press=self.mostrar_mensagem)
        layout.add_widget(self.button)

        # MENSAGEM
        self.message_label = Label(
            text="",
            font_size=20,
            size_hint=(1, 0.4),
            halign="center",
            valign="middle"
        )
        self.message_label.bind(size=self.message_label.setter('text_size'))
        layout.add_widget(self.message_label)
 # Retorna ao layout e add a idade e especificaçoes
        return layout

    def mostrar_mensagem(self, instance):
        nome = self.text_input_nome.text.strip()
        idade_texto = self.text_input_idade.text.strip()

        if not nome:
            self.message_label.text = "Por favor, digite seu nome"
            return

        if not idade_texto:
            self.message_label.text = "Por favor, digite sua idade"
            return

        try:
            idade = int(idade_texto)

            if idade < 18:
                self.message_label.text = f"ola, {nome}! vc e menor de idade"
            elif idade >= 60:
                self.message_label.text = f"ola, {nome}! vc e idoso"
            else:
                self.message_label.text = f"ola, {nome}! vc e maior de idade"

        except ValueError:
            self.message_label.text = "idade invalida"


if __name__ == "__main__":
    WelcomeApp().run()
