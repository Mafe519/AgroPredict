from datetime import date
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether,
)
from reportlab.platypus.flowables import HRFlowable

from ..domain.entities.doenca import Doenca
from ..domain.entities.produto import Produto

VERDE_ESCURO = HexColor("#2E7D32")
VERDE_CLARO = HexColor("#A5D6A7")
VERDE_FUNDO = HexColor("#E8F5E9")
CINZA = HexColor("#757575")
CINZA_CLARO = HexColor("#F5F5F5")
LARANJA = HexColor("#E65100")


class PDFService:
    def gerar_receituario(
        self,
        caminho_saida: str,
        doenca: Doenca,
        produto: Produto,
        area_ha: float,
        data_emissao: date,
        confianca: float,
    ) -> None:
        doc = SimpleDocTemplate(
            caminho_saida,
            pagesize=A4,
            rightMargin=2 * cm,
            leftMargin=2 * cm,
            topMargin=1.5 * cm,
            bottomMargin=1.5 * cm,
        )

        styles = getSampleStyleSheet()
        story = []

        # ── Cabeçalho ──────────────────────────────────────────────
        estilo_titulo = ParagraphStyle(
            "Titulo",
            parent=styles["Normal"],
            fontSize=20,
            textColor=white,
            alignment=TA_CENTER,
            fontName="Helvetica-Bold",
            spaceAfter=2,
        )
        estilo_subtitulo = ParagraphStyle(
            "Subtitulo",
            parent=styles["Normal"],
            fontSize=11,
            textColor=white,
            alignment=TA_CENTER,
            fontName="Helvetica",
        )

        cabecalho = Table(
            [[Paragraph("DOCUMENTO TÉCNICO FITOSSANITÁRIO", estilo_titulo)],
             [Paragraph("AgroPredict — Identificação de Doenças do Maracujazeiro", estilo_subtitulo)]],
            colWidths=[doc.width],
        )
        cabecalho.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), VERDE_ESCURO),
            ("TOPPADDING", (0, 0), (-1, -1), 9),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ("ROUNDEDCORNERS", (0, 0), (-1, -1), 6),
        ]))
        story.append(cabecalho)
        story.append(Spacer(1, 0.3 * cm))

        # ── Data de emissão ────────────────────────────────────────
        estilo_data = ParagraphStyle(
            "Data", parent=styles["Normal"],
            fontSize=9, textColor=CINZA, alignment=TA_LEFT,
        )
        story.append(Paragraph(
            f"Data de Emissão: <b>{data_emissao.strftime('%d/%m/%Y')}</b>",
            estilo_data,
        ))
        story.append(Spacer(1, 0.3 * cm))
        story.append(HRFlowable(width="100%", thickness=1, color=VERDE_CLARO))
        story.append(Spacer(1, 0.3 * cm))

        # ── Diagnóstico ────────────────────────────────────────────
        story.append(self._secao("DIAGNÓSTICO IDENTIFICADO", doc.width))
        story.append(Spacer(1, 0.2 * cm))

        confianca_pct = f"{confianca * 100:.2f}%".replace(".", ",")
        cor_conf = VERDE_ESCURO if confianca >= 0.7 else LARANJA

        diag_data = [
            ["Doença Identificada:", doenca.nome_comum],
            ["Nome Científico:", doenca.nome_cientifico or "—"],
            ["Confiança da Análise:", confianca_pct],
            ["Área Afetada:", f"{area_ha:.2f} hectare(s)".replace(".", ",")],
        ]
        story.append(self._tabela_info(diag_data, doc.width, cor_conf_row=2))
        story.append(Spacer(1, 0.3 * cm))

        # ── Produto registrado ─────────────────────────────────────
        story.append(self._secao("PRODUTO REGISTRADO PARA O ALVO", doc.width))
        story.append(Spacer(1, 0.2 * cm))

        qtd = produto.calcular_quantidade(area_ha)
        alvo = " — ".join(x for x in (produto.alvo_nome_comum, produto.alvo_cientifico) if x)
        prod_data = [
            ["Nome Comercial:", produto.nome_comercial],
            ["Registro MAPA:", produto.registro_mapa or "—"],
            ["Ingrediente Ativo:", produto.ingrediente_ativo or "—"],
            ["Grupo Químico:", produto.grupo_quimico or "—"],
            ["Alvo na Bula:", alvo or "—"],
            ["Dose na Bula:", f"{produto.dose_valor} {produto.dose_unidade}" if produto.dose_valor else "—"],
            ["Quantidade para a Área:", qtd if qtd else "Consulte o agrônomo"],
            ["Volume de Calda:", produto.vol_calda or "—"],
            ["Nº Máx. Aplicações:", produto.num_aplicacoes or "—"],
            ["Intervalo entre Aplicações:", produto.intervalo_aplicacoes or "—"],
            ["Intervalo de Segurança:", produto.intervalo_seguranca or "—"],
            ["Versão da Bula:", produto.bula_versao or "—"],
        ]
        if produto.restricoes:
            prod_data.append(["Restrições:", produto.restricoes])
        story.append(self._tabela_info(prod_data, doc.width))
        story.append(Spacer(1, 0.3 * cm))

        # ── Modo de Aplicação / Observações ───────────────────────
        if produto.observacoes:
            story.append(self._secao("OBSERVAÇÕES IMPORTANTES", doc.width))
            story.append(Spacer(1, 0.2 * cm))
            estilo_obs = ParagraphStyle(
                "Obs", parent=styles["Normal"],
                fontSize=9, textColor=black, alignment=TA_JUSTIFY,
                leading=14,
            )
            obs_table = Table(
                [[Paragraph(produto.observacoes, estilo_obs)]],
                colWidths=[doc.width],
            )
            obs_table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), VERDE_FUNDO),
                ("BOX", (0, 0), (-1, -1), 0.5, VERDE_CLARO),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ]))
            story.append(obs_table)
            story.append(Spacer(1, 0.3 * cm))

        # ── Recomendações gerais de manejo ─────────────────────────
        story.append(self._secao("RECOMENDAÇÕES GERAIS DE MANEJO", doc.width))
        story.append(Spacer(1, 0.2 * cm))
        estilo_rec = ParagraphStyle(
            "Rec", parent=styles["Normal"],
            fontSize=9, textColor=black, leading=14,
        )
        story.append(Paragraph(doenca.recomendacoes.replace("\n", "<br/>"), estilo_rec))
        story.append(Spacer(1, 0.3 * cm))

        # ── Aviso Legal ────────────────────────────────────────────
        estilo_aviso = ParagraphStyle(
            "Aviso", parent=styles["Normal"],
            fontSize=8, textColor=CINZA, alignment=TA_CENTER, leading=12,
        )
        aviso = Paragraph(
            "<b>Aviso:</b> este documento técnico foi gerado por sistema de Inteligência Artificial com finalidade "
            "orientativa e não substitui o receituário agronômico.<br/>"
            "A venda de agrotóxicos aos usuários exige receita agronômica emitida por profissional legalmente "
            "habilitado, salvo casos excepcionais previstos em regulamento (Lei nº 14.785/2023, art. 39).",
            estilo_aviso,
        )
        story.append(KeepTogether([
            HRFlowable(width="100%", thickness=1, color=VERDE_CLARO),
            Spacer(1, 0.2 * cm),
            aviso,
        ]))

        doc.build(story)

    def _secao(self, titulo: str, largura: float) -> Table:
        estilo = ParagraphStyle(
            "Secao",
            fontSize=10,
            textColor=white,
            fontName="Helvetica-Bold",
            alignment=TA_LEFT,
        )
        t = Table([[Paragraph(titulo, estilo)]], colWidths=[largura])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), VERDE_ESCURO),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ]))
        return t

    def _tabela_info(self, dados: list, largura: float, cor_conf_row: int = -1) -> Table:
        col_label = largura * 0.38
        col_valor = largura * 0.62
        estilo_label = ParagraphStyle(
            "Label", fontSize=9, fontName="Helvetica-Bold", textColor=CINZA,
        )
        estilo_valor = ParagraphStyle(
            "Valor", fontSize=9, fontName="Helvetica", textColor=black,
        )

        rows = []
        for label, valor in dados:
            rows.append([
                Paragraph(label, estilo_label),
                Paragraph(str(valor), estilo_valor),
            ])

        t = Table(rows, colWidths=[col_label, col_valor])
        style_cmds = [
            ("GRID", (0, 0), (-1, -1), 0.3, VERDE_CLARO),
            ("ROWBACKGROUNDS", (0, 0), (-1, -1), [white, CINZA_CLARO]),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ]
        t.setStyle(TableStyle(style_cmds))
        return t
