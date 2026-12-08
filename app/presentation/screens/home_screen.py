from kivy.uix.screenmanager import Screen
from kivy.lang import Builder
from kivy.clock import Clock

from ...services.image_service import escolher_da_galeria, capturar_camera, copiar_para_temp
from ...services.api_service import APIService

KV = """
#:import MDButtonIcon kivymd.uix.button
#:import MDButtonText kivymd.uix.button

<HomeScreen>:
    name: "home"
    MDBoxLayout:
        orientation: "vertical"
        md_bg_color: app.theme_cls.backgroundColor

        # ── Cabeçalho ──────────────────────────────────────────────
        MDBoxLayout:
            orientation: "vertical"
            size_hint_y: None
            height: "220dp"
            md_bg_color: app.theme_cls.primaryColor
            padding: "24dp"
            spacing: "8dp"

            Widget:
                size_hint_y: None
                height: "20dp"

            MDLabel:
                text: "🍃"
                font_size: "52sp"
                halign: "center"
                size_hint_y: None
                height: self.texture_size[1]

            MDLabel:
                text: "Agropredict"
                font_style: "Headline"
                role: "large"
                halign: "center"
                theme_text_color: "Custom"
                text_color: 1, 1, 1, 1
                size_hint_y: None
                height: self.texture_size[1]

            MDLabel:
                text: "Sistema Especialista em Maracujá"
                font_style: "Body"
                role: "small"
                halign: "center"
                theme_text_color: "Custom"
                text_color: 0.9, 0.9, 0.9, 1
                size_hint_y: None
                height: self.texture_size[1]

        # ── Conteúdo central ───────────────────────────────────────
        ScrollView:
            MDBoxLayout:
                orientation: "vertical"
                padding: "24dp"
                spacing: "16dp"
                adaptive_height: True

                Widget:
                    size_hint_y: None
                    height: "20dp"

                MDLabel:
                    text: "Identifique doenças em frutos de maracujá de forma rápida e simples."
                    halign: "center"
                    font_style: "Body"
                    role: "large"
                    theme_text_color: "Secondary"
                    size_hint_y: None
                    height: self.texture_size[1]

                Widget:
                    size_hint_y: None
                    height: "8dp"

                # Card de status da API
                MDCard:
                    id: status_card
                    orientation: "vertical"
                    padding: "16dp"
                    size_hint_y: None
                    height: "60dp"
                    md_bg_color: app.theme_cls.surfaceContainerHighestColor

                    MDBoxLayout:
                        orientation: "horizontal"
                        spacing: "8dp"

                        MDIcon:
                            id: status_icon
                            icon: "circle-outline"
                            theme_text_color: "Custom"
                            text_color: 0.6, 0.6, 0.6, 1
                            size_hint_x: None
                            width: "24dp"

                        MDLabel:
                            id: status_label
                            text: "Verificando conexão com o servidor..."
                            font_style: "Body"
                            role: "small"
                            theme_text_color: "Secondary"

                Widget:
                    size_hint_y: None
                    height: "16dp"

                # Botão Galeria
                MDButton:
                    style: "filled"
                    theme_bg_color: "Custom"
                    md_bg_color: app.theme_cls.primaryColor
                    size_hint_x: 1
                    height: "56dp"
                    on_release: root.abrir_galeria()

                    MDButtonIcon:
                        icon: "image-multiple"

                    MDButtonText:
                        text: "Selecionar da Galeria"
                        font_size: "16sp"

                # Botão Câmera
                MDButton:
                    style: "outlined"
                    size_hint_x: 1
                    height: "56dp"
                    on_release: root.abrir_camera()

                    MDButtonIcon:
                        icon: "camera"

                    MDButtonText:
                        text: "Tirar Foto"
                        font_size: "16sp"

                Widget:
                    size_hint_y: None
                    height: "24dp"

                MDLabel:
                    text: "Como usar"
                    font_style: "Title"
                    role: "medium"
                    halign: "center"
                    size_hint_y: None
                    height: self.texture_size[1]

                MDBoxLayout:
                    orientation: "vertical"
                    spacing: "8dp"
                    size_hint_y: None
                    height: self.minimum_height

                    InstrucaoItem:
                        numero: "1"
                        texto: "Fotografe ou selecione uma imagem do fruto"

                    InstrucaoItem:
                        numero: "2"
                        texto: "Confirme a imagem na tela de pré-visualização"

                    InstrucaoItem:
                        numero: "3"
                        texto: "Aguarde a análise do sistema de IA"

                    InstrucaoItem:
                        numero: "4"
                        texto: "Veja o diagnóstico e gere o documento técnico"

                Widget:
                    size_hint_y: None
                    height: "32dp"

<InstrucaoItem>:
    orientation: "horizontal"
    spacing: "12dp"
    size_hint_y: None
    height: "48dp"
    padding: "4dp", "4dp"

    MDBoxLayout:
        size_hint_x: None
        width: "32dp"
        md_bg_color: app.theme_cls.primaryColor
        radius: [16]
        MDLabel:
            text: root.numero
            halign: "center"
            theme_text_color: "Custom"
            text_color: 1, 1, 1, 1
            font_style: "Label"
            role: "large"

    MDLabel:
        text: root.texto
        font_style: "Body"
        role: "medium"
        theme_text_color: "Secondary"
"""

Builder.load_string(KV)


from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty


class InstrucaoItem(BoxLayout):
    numero = StringProperty("")
    texto = StringProperty("")


class HomeScreen(Screen):
    _api_ok = False

    def on_enter(self):
        Clock.schedule_once(self._verificar_api, 0.5)

    def _verificar_api(self, *args):
        api = APIService(self.manager.api_url)
        ok = api.health_check()
        self._api_ok = ok
        icon = self.ids.status_icon
        label = self.ids.status_label
        if ok:
            icon.icon = "check-circle"
            icon.text_color = (0.18, 0.49, 0.2, 1)
            label.text = "Servidor conectado e pronto"
        else:
            icon.icon = "alert-circle"
            icon.text_color = (0.8, 0.2, 0.1, 1)
            label.text = "Servidor offline — verifique a conexão"

    def abrir_galeria(self):
        escolher_da_galeria(self._on_imagem_selecionada)

    def abrir_camera(self):
        if hasattr(self.manager, 'temp_dir'):
            capturar_camera(self._on_imagem_selecionada, self.manager.temp_dir)
        else:
            self._mostrar_aviso_camera()

    def _on_imagem_selecionada(self, caminho):
        if not caminho:
            return
        from kivy.clock import mainthread

        @mainthread
        def _navegar():
            preview = self.manager.get_screen("preview")
            preview.definir_imagem(caminho)
            self.manager.current = "preview"

        _navegar()

    def _mostrar_aviso_camera(self):
        from kivymd.uix.dialog import (
            MDDialog, MDDialogHeadlineText, MDDialogSupportingText, MDDialogButtonContainer,
        )
        from kivymd.uix.button import MDButton, MDButtonText

        btn = MDButton(style="text")
        btn.add_widget(MDButtonText(text="OK"))
        dialog = MDDialog(
            MDDialogHeadlineText(text="Câmera"),
            MDDialogSupportingText(
                text="A câmera está disponível apenas no dispositivo Android. "
                     "No desktop, utilize a opção 'Selecionar da Galeria'."
            ),
            MDDialogButtonContainer(btn),
        )
        btn.bind(on_release=lambda x: dialog.dismiss())
        dialog.open()
