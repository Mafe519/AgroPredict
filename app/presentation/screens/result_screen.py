from kivy.uix.screenmanager import Screen
from kivy.lang import Builder
from kivy.properties import StringProperty, NumericProperty, BooleanProperty, ObjectProperty
from kivy.uix.boxlayout import BoxLayout

KV = """
#:import MDButtonIcon kivymd.uix.button
#:import MDButtonText kivymd.uix.button
#:import MDLinearProgressIndicator kivymd.uix.progressindicator
#:import MDDivider kivymd.uix.divider

<ResultScreen>:
    name: "result"
    MDBoxLayout:
        orientation: "vertical"
        md_bg_color: app.theme_cls.backgroundColor

        # ── AppBar ─────────────────────────────────────────────────
        MDTopAppBar:
            type: "small"
            MDTopAppBarLeadingButtonContainer:
                MDActionTopAppBarButton:
                    icon: "home"
                    on_release: root.ir_inicio()
            MDTopAppBarTitle:
                text: "Resultado da Análise"
            MDTopAppBarTrailingButtonContainer:
                MDActionTopAppBarButton:
                    icon: "share-variant"
                    on_release: root.compartilhar()

        ScrollView:
            MDBoxLayout:
                orientation: "vertical"
                padding: "16dp"
                spacing: "12dp"
                adaptive_height: True

                # ── Imagem analisada ───────────────────────────────
                MDCard:
                    size_hint_y: None
                    height: "220dp"
                    md_bg_color: 0, 0, 0, 1
                    radius: [12]
                    AsyncImage:
                        source: root.imagem_exibicao or root.imagem_path
                        allow_stretch: True
                        keep_ratio: True

                # ── Card do diagnóstico ────────────────────────────
                MDCard:
                    orientation: "vertical"
                    padding: "16dp"
                    spacing: "8dp"
                    size_hint_y: None
                    height: self.minimum_height
                    md_bg_color: app.theme_cls.surfaceContainerHighestColor

                    MDBoxLayout:
                        orientation: "horizontal"
                        size_hint_y: None
                        height: "32dp"
                        spacing: "8dp"

                        MDIcon:
                            icon: root.icone_status
                            theme_text_color: "Custom"
                            text_color: root.cor_status
                            size_hint_x: None
                            width: "28dp"

                        MDLabel:
                            text: "DIAGNÓSTICO"
                            font_style: "Label"
                            role: "large"
                            theme_text_color: "Secondary"

                    MDLabel:
                        text: root.nome_comum
                        font_style: "Title"
                        role: "large"
                        size_hint_y: None
                        height: self.texture_size[1]
                        theme_text_color: "Custom"
                        text_color: root.cor_status

                    MDBoxLayout:
                        orientation: "horizontal"
                        size_hint_y: None
                        height: "28dp"
                        spacing: "8dp"

                        MDLabel:
                            text: "Confiança da IA:"
                            font_style: "Body"
                            role: "small"
                            theme_text_color: "Secondary"
                            size_hint_x: None
                            width: "120dp"

                        MDLinearProgressIndicator:
                            value: root.confianca * 100
                            size_hint_x: 1

                        MDLabel:
                            text: root.confianca_texto
                            font_style: "Label"
                            role: "large"
                            theme_text_color: "Secondary"
                            size_hint_x: None
                            width: "48dp"

                # ── Seção de informações da doença ─────────────────
                SecaoInfo:
                    titulo: "Descrição"
                    icone: "information-outline"
                    conteudo: root.descricao

                SecaoInfo:
                    titulo: "Sintomas Característicos"
                    icone: "alert-circle-outline"
                    conteudo: root.sintomas

                SecaoInfo:
                    titulo: "Impactos na Produção"
                    icone: "trending-down"
                    conteudo: root.impactos

                SecaoInfo:
                    titulo: "Recomendações de Manejo"
                    icone: "leaf"
                    conteudo: root.recomendacoes

                # ── Botão receituário ──────────────────────────────
                MDBoxLayout:
                    size_hint_y: None
                    height: "56dp"
                    opacity: 1 if root.tem_produtos else 0
                    disabled: not root.tem_produtos

                    MDButton:
                        style: "filled"
                        size_hint_x: 1
                        theme_bg_color: "Custom"
                        md_bg_color: app.theme_cls.primaryColor
                        on_release: root.gerar_receituario()

                        MDButtonIcon:
                            icon: "file-document-edit"

                        MDButtonText:
                            text: "Ver Recomendação Técnica"
                            font_size: "15sp"

                Widget:
                    size_hint_y: None
                    height: "24dp"

<SecaoInfo>:
    orientation: "vertical"
    spacing: "4dp"
    size_hint_y: None
    height: self.minimum_height
    padding: 0

    MDBoxLayout:
        orientation: "horizontal"
        spacing: "8dp"
        size_hint_y: None
        height: "28dp"

        MDIcon:
            icon: root.icone
            theme_text_color: "Custom"
            text_color: app.theme_cls.primaryColor
            size_hint_x: None
            width: "24dp"

        MDLabel:
            text: root.titulo
            font_style: "Title"
            role: "small"
            theme_text_color: "Primary"

    MDDivider:

    MDLabel:
        text: root.conteudo
        font_style: "Body"
        role: "medium"
        size_hint_y: None
        height: self.texture_size[1]
        theme_text_color: "Secondary"
        padding: "4dp", "4dp"
"""

Builder.load_string(KV)


class SecaoInfo(BoxLayout):
    titulo = StringProperty("")
    icone = StringProperty("information")
    conteudo = StringProperty("")


class ResultScreen(Screen):
    imagem_path = StringProperty("")
    imagem_exibicao = StringProperty("")
    nome_comum = StringProperty("")
    confianca = NumericProperty(0.0)
    confianca_texto = StringProperty("0%")
    descricao = StringProperty("")
    sintomas = StringProperty("")
    impactos = StringProperty("")
    recomendacoes = StringProperty("")
    is_saudavel = BooleanProperty(False)
    tem_produtos = BooleanProperty(False)
    icone_status = StringProperty("alert-circle")
    cor_status = ObjectProperty((0.8, 0.2, 0.1, 1))

    _doenca = None
    _produtos = []
    _classe = ""

    def on_confianca(self, instance, value):
        pct = value * 100
        self.confianca_texto = f"{pct:.2f}%".replace(".", ",")

    def carregar_resultado(self, imagem_path, classe, nome_comum, confianca, doenca, produtos, imagem_exibicao=""):
        self._classe = classe
        self._doenca = doenca
        self._produtos = produtos

        self.imagem_exibicao = imagem_exibicao or ""
        self.imagem_path = imagem_path
        self.nome_comum = nome_comum
        self.confianca = confianca
        self.is_saudavel = (classe == "fruit_healthy")
        self.tem_produtos = bool(doenca and produtos)

        if doenca:
            self.descricao = doenca.descricao or ""
            self.sintomas = doenca.sintomas or ""
            self.impactos = doenca.impactos or ""
            self.recomendacoes = doenca.recomendacoes or ""

        if self.is_saudavel:
            self.icone_status = "check-circle"
            self.cor_status = (0.18, 0.49, 0.2, 1)
        else:
            self.icone_status = "alert-circle"
            self.cor_status = (0.8, 0.2, 0.1, 1)

    def ir_inicio(self):
        self.manager.current = "home"

    def gerar_receituario(self):
        if not self._doenca or not self._produtos:
            return
        rec_screen = self.manager.get_screen("receituario")
        rec_screen.carregar_dados(
            doenca=self._doenca,
            produtos=self._produtos,
            imagem_path=self.imagem_path,
            confianca=self.confianca,
        )
        self.manager.current = "receituario"

    def compartilhar(self):
        from kivymd.uix.snackbar import MDSnackbar, MDSnackbarText
        snackbar = MDSnackbar(
            MDSnackbarText(text="Gere o documento técnico para compartilhar o PDF."),
            y="24dp",
            pos_hint={"center_x": 0.5},
            size_hint_x=0.9,
            duration=2,
        )
        snackbar.open()
