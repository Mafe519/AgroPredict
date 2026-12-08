import threading
from kivy.uix.screenmanager import Screen
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.clock import mainthread

KV = """
#:import MDButtonIcon kivymd.uix.button
#:import MDButtonText kivymd.uix.button
#:import MDLinearProgressIndicator kivymd.uix.progressindicator

<PreviewScreen>:
    name: "preview"
    MDBoxLayout:
        orientation: "vertical"
        md_bg_color: app.theme_cls.backgroundColor

        # ── AppBar ─────────────────────────────────────────────────
        MDTopAppBar:
            type: "small"
            MDTopAppBarLeadingButtonContainer:
                MDActionTopAppBarButton:
                    icon: "arrow-left"
                    on_release: root.voltar()
            MDTopAppBarTitle:
                text: "Pré-visualização"

        # ── Imagem ─────────────────────────────────────────────────
        MDBoxLayout:
            orientation: "vertical"
            padding: "16dp"
            spacing: "16dp"

            MDLabel:
                text: "Verifique se a imagem está nítida e centralizada no fruto antes de analisar."
                halign: "center"
                font_style: "Body"
                role: "small"
                theme_text_color: "Secondary"
                size_hint_y: None
                height: self.texture_size[1]

            MDCard:
                size_hint: 1, 1
                md_bg_color: 0, 0, 0, 1
                radius: [12]

                AsyncImage:
                    id: img_preview
                    source: root.imagem_path
                    allow_stretch: True
                    keep_ratio: True

            # ── Indicador de carregamento ──────────────────────────
            MDBoxLayout:
                id: loading_box
                orientation: "vertical"
                spacing: "8dp"
                size_hint_y: None
                height: "0dp"
                opacity: 0

                MDLinearProgressIndicator:
                    id: progress_bar

                MDLabel:
                    id: loading_label
                    text: "Analisando imagem..."
                    halign: "center"
                    font_style: "Body"
                    role: "small"
                    theme_text_color: "Secondary"
                    size_hint_y: None
                    height: self.texture_size[1]

            # ── Botões ─────────────────────────────────────────────
            MDBoxLayout:
                orientation: "horizontal"
                spacing: "12dp"
                size_hint_y: None
                height: "52dp"

                MDButton:
                    style: "outlined"
                    size_hint_x: 0.4
                    on_release: root.trocar_imagem()

                    MDButtonIcon:
                        icon: "image-edit"

                    MDButtonText:
                        text: "Trocar"

                MDButton:
                    style: "filled"
                    size_hint_x: 0.6
                    on_release: root.analisar()

                    MDButtonIcon:
                        icon: "magnify-scan"

                    MDButtonText:
                        text: "Analisar"
                        font_size: "16sp"
"""

Builder.load_string(KV)

from kivy.animation import Animation


class PreviewScreen(Screen):
    imagem_path = StringProperty("")

    def definir_imagem(self, caminho: str):
        self.imagem_path = caminho

    def voltar(self):
        self.manager.current = "home"

    def trocar_imagem(self):
        from ...services.image_service import escolher_da_galeria
        escolher_da_galeria(lambda p: self.definir_imagem(p) if p else None)

    def analisar(self):
        if not self.imagem_path:
            return
        self._mostrar_carregando(True)
        threading.Thread(target=self._executar_analise, daemon=True).start()

    def _executar_analise(self):
        from ...services.api_service import APIService
        from ...services.image_service import desenhar_deteccoes
        from ...data.repositories import DoencaRepository, ProdutoRepository

        try:
            api = APIService(self.manager.api_url)
            resultado = api.predict(self.imagem_path)
            predictions = resultado.get("predictions", [])

            if not predictions:
                self._on_erro(
                    resultado.get("mensagem") or "Nenhum fruto foi detectado. Tente outra foto.",
                    titulo="Nenhum fruto detectado",
                )
                return

            top = max(predictions, key=lambda p: p["confianca"])
            doenca_repo = DoencaRepository()
            produto_repo = ProdutoRepository()

            doenca = doenca_repo.get_by_classe(top["classe"])
            produtos = produto_repo.list_by_doenca(doenca.id) if doenca else []
            imagem_exibicao = desenhar_deteccoes(self.imagem_path, predictions, self.manager.temp_dir)

            self._on_sucesso(top, doenca, produtos, imagem_exibicao)

        except Exception as e:
            self._on_erro(str(e))

    @mainthread
    def _mostrar_carregando(self, ativo: bool):
        box = self.ids.loading_box
        if ativo:
            box.height = "56dp"
            box.opacity = 1
        else:
            box.height = "0dp"
            box.opacity = 0

    @mainthread
    def _on_sucesso(self, top, doenca, produtos, imagem_exibicao):
        self._mostrar_carregando(False)
        result_screen = self.manager.get_screen("result")
        result_screen.carregar_resultado(
            imagem_path=self.imagem_path,
            classe=top["classe"],
            nome_comum=top["nome_comum"],
            confianca=top["confianca"],
            doenca=doenca,
            produtos=produtos,
            imagem_exibicao=imagem_exibicao,
        )
        self.manager.current = "result"

    @mainthread
    def _on_erro(self, mensagem: str, titulo: str = "Erro na Análise"):
        self._mostrar_carregando(False)
        from kivymd.uix.dialog import (
            MDDialog, MDDialogHeadlineText, MDDialogSupportingText, MDDialogButtonContainer,
        )
        from kivymd.uix.button import MDButton, MDButtonText

        btn = MDButton(style="text")
        btn.add_widget(MDButtonText(text="OK"))
        dialog = MDDialog(
            MDDialogHeadlineText(text=titulo),
            MDDialogSupportingText(text=mensagem),
            MDDialogButtonContainer(btn),
        )
        btn.bind(on_release=lambda x: dialog.dismiss())
        dialog.open()
