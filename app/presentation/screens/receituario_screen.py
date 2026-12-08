import os
import threading
from kivy.uix.screenmanager import Screen
from kivy.lang import Builder
from kivy.properties import StringProperty, NumericProperty, ObjectProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.clock import mainthread

KV = """
#:import MDButtonIcon kivymd.uix.button
#:import MDButtonText kivymd.uix.button
#:import MDLinearProgressIndicator kivymd.uix.progressindicator
#:import MDDivider kivymd.uix.divider
#:import MDTextFieldLeadingIcon kivymd.uix.textfield
#:import MDTextFieldHintText kivymd.uix.textfield
#:import MDTextFieldHelperText kivymd.uix.textfield

<ReceituarioScreen>:
    name: "receituario"
    MDBoxLayout:
        orientation: "vertical"
        md_bg_color: app.theme_cls.backgroundColor

        MDTopAppBar:
            type: "small"
            MDTopAppBarLeadingButtonContainer:
                MDActionTopAppBarButton:
                    icon: "arrow-left"
                    on_release: root.voltar()
            MDTopAppBarTitle:
                text: "Recomendação Técnica"

        ScrollView:
            MDBoxLayout:
                orientation: "vertical"
                padding: "16dp"
                spacing: "12dp"
                adaptive_height: True

                # ── Seletor de produto ─────────────────────────────
                MDCard:
                    orientation: "vertical"
                    padding: "16dp"
                    spacing: "12dp"
                    size_hint_y: None
                    height: self.minimum_height
                    md_bg_color: app.theme_cls.surfaceContainerHighestColor

                    MDLabel:
                        text: "Produtos Registrados"
                        font_style: "Title"
                        role: "medium"
                        size_hint_y: None
                        height: self.texture_size[1]

                    MDBoxLayout:
                        id: produtos_box
                        orientation: "vertical"
                        spacing: "8dp"
                        size_hint_y: None
                        height: self.minimum_height

                # ── Área afetada ───────────────────────────────────
                MDCard:
                    orientation: "vertical"
                    padding: "16dp"
                    spacing: "12dp"
                    size_hint_y: None
                    height: self.minimum_height
                    md_bg_color: app.theme_cls.surfaceContainerHighestColor

                    MDLabel:
                        text: "Área da Lavoura"
                        font_style: "Title"
                        role: "medium"
                        size_hint_y: None
                        height: self.texture_size[1]

                    MDTextField:
                        id: area_field
                        mode: "outlined"
                        input_filter: "float"
                        MDTextFieldLeadingIcon:
                            icon: "map-marker-radius"
                        MDTextFieldHintText:
                            text: "Área afetada (hectares)"
                        MDTextFieldHelperText:
                            text: "Informe a área para calcular a quantidade necessária"
                            mode: "persistent"

                # ── Preview do receituário ─────────────────────────
                MDCard:
                    id: preview_card
                    orientation: "vertical"
                    padding: "16dp"
                    spacing: "8dp"
                    size_hint_y: None
                    height: self.minimum_height
                    opacity: 0

                    MDLabel:
                        text: "Resumo da Recomendação"
                        font_style: "Title"
                        role: "medium"
                        size_hint_y: None
                        height: self.texture_size[1]

                    MDDivider:

                    LinhaDado:
                        rotulo: "Doença:"
                        valor: root.nome_doenca

                    LinhaDado:
                        rotulo: "Produto:"
                        valor: root.nome_produto

                    LinhaDado:
                        rotulo: "Registro MAPA:"
                        valor: root.registro_mapa

                    LinhaDado:
                        rotulo: "Ingrediente Ativo:"
                        valor: root.ingrediente_ativo

                    LinhaDado:
                        rotulo: "Alvo na bula:"
                        valor: root.alvo

                    LinhaDado:
                        rotulo: "Dose na bula:"
                        valor: root.dose_texto

                    LinhaDado:
                        rotulo: "Qtd. para a área:"
                        valor: root.quantidade_calculada

                    LinhaDado:
                        rotulo: "Volume de Calda:"
                        valor: root.vol_calda

                    LinhaDado:
                        rotulo: "Nº Aplicações:"
                        valor: root.num_aplicacoes

                    LinhaDado:
                        rotulo: "Intervalo entre aplicações:"
                        valor: root.intervalo_aplicacoes

                    LinhaDado:
                        rotulo: "Intervalo de segurança:"
                        valor: root.intervalo_seguranca

                # ── Botões de ação ─────────────────────────────────
                MDBoxLayout:
                    orientation: "vertical"
                    spacing: "10dp"
                    size_hint_y: None
                    height: self.minimum_height

                    MDButton:
                        style: "filled"
                        size_hint_x: 1
                        height: "52dp"
                        theme_bg_color: "Custom"
                        md_bg_color: app.theme_cls.primaryColor
                        on_release: root.gerar_pdf()

                        MDButtonIcon:
                            icon: "file-pdf-box"

                        MDButtonText:
                            text: "Gerar e Salvar PDF"
                            font_size: "15sp"

                    MDButton:
                        id: btn_compartilhar
                        style: "outlined"
                        size_hint_x: 1
                        height: "52dp"
                        disabled: True
                        on_release: root.compartilhar_pdf()

                        MDButtonIcon:
                            icon: "share-variant"

                        MDButtonText:
                            text: "Compartilhar PDF"
                            font_size: "15sp"

                MDBoxLayout:
                    id: loading_box
                    orientation: "vertical"
                    spacing: "8dp"
                    size_hint_y: None
                    height: "0dp"
                    opacity: 0

                    MDLinearProgressIndicator:

                    MDLabel:
                        text: "Gerando PDF..."
                        halign: "center"
                        font_style: "Body"
                        role: "small"
                        theme_text_color: "Secondary"
                        size_hint_y: None
                        height: self.texture_size[1]

                Widget:
                    size_hint_y: None
                    height: "24dp"

<LinhaDado>:
    orientation: "horizontal"
    size_hint_y: None
    height: "28dp"
    spacing: "8dp"

    MDLabel:
        text: root.rotulo
        font_style: "Body"
        role: "small"
        theme_text_color: "Secondary"
        size_hint_x: 0.42

    MDLabel:
        text: root.valor
        font_style: "Body"
        role: "medium"
        size_hint_x: 0.58
        shorten: True
        shorten_from: "right"
"""

Builder.load_string(KV)


class LinhaDado(BoxLayout):
    rotulo = StringProperty("")
    valor = StringProperty("")


class ReceituarioScreen(Screen):
    nome_doenca = StringProperty("")
    nome_produto = StringProperty("")
    ingrediente_ativo = StringProperty("")
    dose_texto = StringProperty("")
    quantidade_calculada = StringProperty("Informe a área")
    vol_calda = StringProperty("")
    num_aplicacoes = StringProperty("")
    intervalo_aplicacoes = StringProperty("")
    intervalo_seguranca = StringProperty("")
    registro_mapa = StringProperty("")
    alvo = StringProperty("")

    _doenca = None
    _produtos = []
    _produto_selecionado = None
    _imagem_path = ""
    _confianca = 0.0
    _caminho_pdf = None

    def carregar_dados(self, doenca, produtos, imagem_path, confianca):
        self._doenca = doenca
        self._produtos = produtos
        self._imagem_path = imagem_path
        self._confianca = confianca
        self._caminho_pdf = None
        self.nome_doenca = doenca.nome_comum if doenca else ""

        # Popula os botões de seleção de produto
        box = self.ids.produtos_box
        box.clear_widgets()

        if not produtos:
            from kivymd.uix.label import MDLabel
            box.add_widget(MDLabel(
                text="Nenhum produto cadastrado para esta doença.",
                theme_text_color="Secondary",
                font_style="Body", role="medium",
                size_hint_y=None, height="32dp",
            ))
            return

        self._selecionar_produto(produtos[0])

        for p in produtos:
            from kivymd.uix.button import MDButton, MDButtonText
            btn = MDButton(
                style="outlined",
                size_hint=(1, None),
                height="44dp",
            )
            btn_text = MDButtonText(text=p.nome_comercial)
            btn.add_widget(btn_text)
            btn.produto = p
            btn.bind(on_release=lambda x, prod=p: self._selecionar_produto(prod))
            box.add_widget(btn)

        self.ids.area_field.bind(text=self._on_area_changed)

    def _selecionar_produto(self, produto):
        self._produto_selecionado = produto
        self.nome_produto = produto.nome_comercial or ""
        self.ingrediente_ativo = produto.ingrediente_ativo or ""
        self.dose_texto = f"{produto.dose_valor} {produto.dose_unidade}" if produto.dose_valor else ""
        self.vol_calda = produto.vol_calda or ""
        self.num_aplicacoes = produto.num_aplicacoes or ""
        self.intervalo_aplicacoes = produto.intervalo_aplicacoes or ""
        self.intervalo_seguranca = produto.intervalo_seguranca or ""
        self.registro_mapa = produto.registro_mapa or ""
        self.alvo = produto.alvo_cientifico or ""
        self.quantidade_calculada = "Informe a área"
        self._atualizar_quantidade()

    def _on_area_changed(self, instance, value):
        self._atualizar_quantidade()

    def _atualizar_quantidade(self):
        if not self._produto_selecionado:
            return
        try:
            area = float(self.ids.area_field.text.replace(",", "."))
            qtd = self._produto_selecionado.calcular_quantidade(area)
            self.quantidade_calculada = qtd if qtd else "Consulte o agrônomo"
            # Mostra o card de preview
            self.ids.preview_card.opacity = 1
        except (ValueError, AttributeError):
            self.quantidade_calculada = "Informe a área válida"

    def gerar_pdf(self):
        try:
            area = float(self.ids.area_field.text.replace(",", "."))
            if area <= 0:
                raise ValueError
        except ValueError:
            self._snackbar("Informe uma área válida em hectares.")
            return

        if not self._produto_selecionado:
            self._snackbar("Selecione um produto.")
            return

        self._mostrar_carregando(True)
        threading.Thread(target=self._executar_gerar_pdf, args=(area,), daemon=True).start()

    def _executar_gerar_pdf(self, area: float):
        try:
            from ...domain.usecases.generate_pdf_usecase import GeneratePDFUseCase
            from pathlib import Path

            output_dir = str(Path(__file__).parent.parent.parent / "data" / "local" / "receituarios")
            usecase = GeneratePDFUseCase(output_dir)
            caminho = usecase.execute(
                doenca=self._doenca,
                produto=self._produto_selecionado,
                area_ha=area,
                imagem_path=self._imagem_path,
                confianca=self._confianca,
            )
            self._on_pdf_gerado(caminho)
        except Exception as e:
            self._on_erro_pdf(str(e))

    @mainthread
    def _on_pdf_gerado(self, caminho: str):
        self._caminho_pdf = caminho
        self._mostrar_carregando(False)
        self.ids.btn_compartilhar.disabled = False
        self._snackbar(f"PDF salvo em: {os.path.basename(caminho)}")

    @mainthread
    def _on_erro_pdf(self, mensagem: str):
        self._mostrar_carregando(False)
        self._snackbar(f"Erro ao gerar PDF: {mensagem}")

    def compartilhar_pdf(self):
        if not self._caminho_pdf:
            return
        try:
            from plyer import share
            share.share_text(filepath=self._caminho_pdf)
        except Exception:
            self._snackbar(f"PDF salvo em: {self._caminho_pdf}")

    @mainthread
    def _mostrar_carregando(self, ativo: bool):
        box = self.ids.loading_box
        box.height = "56dp" if ativo else "0dp"
        box.opacity = 1 if ativo else 0

    def _snackbar(self, texto: str):
        from kivymd.uix.snackbar import MDSnackbar, MDSnackbarText
        MDSnackbar(
            MDSnackbarText(text=texto),
            y="24dp",
            pos_hint={"center_x": 0.5},
            size_hint_x=0.9,
            duration=3,
        ).open()

    def voltar(self):
        self.manager.current = "result"
