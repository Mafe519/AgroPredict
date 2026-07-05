from dataclasses import dataclass
from typing import Optional


@dataclass
class Produto:
    id: int
    doenca_id: int
    nome_comercial: str
    ingrediente_ativo: Optional[str]
    grupo_quimico: Optional[str]
    dose_valor: Optional[str]
    dose_unidade: Optional[str]
    vol_calda: Optional[str]
    num_aplicacoes: Optional[str]
    intervalo_seguranca: Optional[str]
    observacoes: Optional[str]

    def calcular_quantidade(self, area_ha: float) -> Optional[str]:
        """Retorna a quantidade necessária para a área informada, quando calculável."""
        try:
            # Extrai valor numérico da dose (pega o maior valor em caso de range)
            dose_str = self.dose_valor or ""
            if "-" in dose_str:
                partes = [p.strip() for p in dose_str.replace(",", ".").split("-")]
                dose_num = float(partes[-1])
            else:
                dose_num = float(dose_str.replace(",", ".").strip())

            unidade = self.dose_unidade or ""

            # Converte dose para quantidade total
            if "100L" in unidade or "100 L" in unidade:
                # Dose por 100L de calda → calcular pelo volume de calda
                vol_str = self.vol_calda or "1000"
                vol_num = float("".join(filter(lambda c: c.isdigit() or c == ".", vol_str.split()[0])))
                total = dose_num * (vol_num / 100) * area_ha
                unidade_resultado = unidade.replace("/100L", "").replace("/100 L", "").strip()
            else:
                total = dose_num * area_ha
                unidade_resultado = unidade.replace("/ha", "").strip()

            return f"{total:,.2f} {unidade_resultado}".replace(",", "X").replace(".", ",").replace("X", ".")
        except Exception:
            return None
