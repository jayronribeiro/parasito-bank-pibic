"""Percorre cada base e preenche InfoDatasets com volume bruto, estrutura, formatos e metadados (1.3)."""


"""Validador e interpretador de informações base de datasets parasitológicos.

Módulo de fundo importável (`src/parasito/dados/informacoes_base.py`) que recebe
os valores das chaves de informações base, valida e interpreta seu conteúdo
(padronizando ausências para `"não informado"`) e retorna o bloco JSON para a
cascata de extração.
"""

#from __future__ import annotations

import math
import re
from typing import Any, Dict

NAO_INFORMADO = "não informado"

_AUSENTES = {
    "",
    "none",
    "null",
    "nan",
    "na",
    "n/a",
    "-",
    "desconhecido",
    "não informado",
    "nao informado",
}


def _interpretar_valor(valor: Any) -> Any:
    """Valida e interpreta o valor de uma chave; retorna 'não informado' se ausente ou inválido."""
    if valor is None or isinstance(valor, bool):
        return NAO_INFORMADO

    if isinstance(valor, int):
        return valor if valor >= 0 else NAO_INFORMADO

    if isinstance(valor, float):
        if math.isnan(valor) or math.isinf(valor) or valor < 0:
            return NAO_INFORMADO
        return int(round(valor))

    if isinstance(valor, str):
        texto = valor.strip()
        if texto.lower() in _AUSENTES or re.search(r"(^|\s)-\d+", texto):
            return NAO_INFORMADO

        match = re.search(r"\d+(?:[.,]\d{3})*(?:[.,]\d+)?", texto)
        if not match:
            return NAO_INFORMADO

        numero_str = match.group(0)
        if re.fullmatch(r"\d{1,3}(?:\.\d{3})+", numero_str):
            return int(numero_str.replace(".", ""))
        if re.fullmatch(r"\d{1,3}(?:,\d{3})+", numero_str):
            return int(numero_str.replace(",", ""))

        try:
            numero = float(numero_str.replace(",", "."))
            return int(round(numero)) if numero >= 0 else NAO_INFORMADO
        except ValueError:
            return NAO_INFORMADO

    return NAO_INFORMADO


def processar_informacoes_base(
    numero_pacientes: Any = None,
    numero_imagens: Any = None,
    numero_laminas: Any = None,
    numero_classes: Any = None,
    numero_instancias: Any = None,
) -> Dict[str, Dict[str, Any]]:
    """Recebe os valores das 5 chaves, valida/interpreta e retorna o bloco JSON."""
    return {
        "analise_informacoes_base": {
            "numero_pacientes": _interpretar_valor(numero_pacientes),
            "numero_imagens": _interpretar_valor(numero_imagens),
            "numero_laminas": _interpretar_valor(numero_laminas),
            "numero_classes": _interpretar_valor(numero_classes),
            "numero_instancias": _interpretar_valor(numero_instancias),
        }
    }