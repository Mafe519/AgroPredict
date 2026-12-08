from dataclasses import dataclass
from typing import Optional


@dataclass
class Produto:
    """Produto com os dados de sua indicação para uma doença, conforme a bula."""
    id: int
    doenca_id: int
    nome_comercial: str
    ingrediente_ativo: Optional[str]
    grupo_quimico: Optional[str]
    dose_valor: Optional[str]
    dose_unidade: Optional[str]
    vol_calda: Optional[str]
    num_aplicacoes: Optional[str]
    intervalo_aplicacoes: Optional[str]
    observacoes: Optional[str]
    registro_mapa: Optional[str] = None
    titular: Optional[str] = None
    classe: Optional[str] = None
    formulacao: Optional[str] = None
    bula_versao: Optional[str] = None
    fonte_url: Optional[str] = None
    restricoes: Optional[str] = None
    alvo_nome_comum: Optional[str] = None
    alvo_cientifico: Optional[str] = None
    intervalo_seguranca: Optional[str] = None
    dose_min: Optional[float] = None
    dose_max: Optional[float] = None
    dose_base: Optional[str] = None
    calda_min: Optional[float] = None
    calda_max: Optional[float] = None

    @staticmethod
    def _formatar_br(val: float) -> str:
        """Número em formato BR: até 2 casas decimais, sem zeros desnecessários."""
        texto = f"{val:.2f}".rstrip("0").rstrip(".")
        if "." not in texto:
            inteiro = int(texto)
            if inteiro >= 1000:
                return f"{inteiro:,}".replace(",", ".")
            return texto
        partes = texto.split(".")
        inteiro_num = int(partes[0])
        inteiro_fmt = f"{inteiro_num:,}".replace(",", ".") if inteiro_num >= 1000 else partes[0]
        return f"{inteiro_fmt},{partes[1]}"

    def calcular_quantidade(self, area_ha: float) -> Optional[str]:
        """Retorna a quantidade (ou a faixa) de produto para a área, quando a bula permite o cálculo."""
        if self.dose_min is None or self.dose_base not in ("ha", "100L") or area_ha <= 0:
            return None

        dose_max = self.dose_max if self.dose_max is not None else self.dose_min
        if self.dose_base == "ha":
            minimo = self.dose_min * area_ha
            maximo = dose_max * area_ha
        else:
            if self.calda_min is None:
                return None
            calda_max = self.calda_max if self.calda_max is not None else self.calda_min
            minimo = self.dose_min * (self.calda_min / 100) * area_ha
            maximo = dose_max * (calda_max / 100) * area_ha

        unidade = (self.dose_unidade or "").split("/")[0].strip()
        if maximo >= 1000 and unidade.lower() in ("ml", "g"):
            minimo /= 1000
            maximo /= 1000
            unidade = "L" if unidade.lower() == "ml" else "kg"

        if abs(maximo - minimo) < 1e-9:
            return f"{Produto._formatar_br(minimo)} {unidade}"
        return f"{Produto._formatar_br(minimo)} a {Produto._formatar_br(maximo)} {unidade}"
