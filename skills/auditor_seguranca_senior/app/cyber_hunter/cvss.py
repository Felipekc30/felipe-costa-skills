"""Calculadora CVSS 3.1 (score base) — implementação da especificação FIRST."""
import math
import re

_AV = {"N": 0.85, "A": 0.62, "L": 0.55, "P": 0.2}
_AC = {"L": 0.77, "H": 0.44}
_PR_U = {"N": 0.85, "L": 0.62, "H": 0.27}
_PR_C = {"N": 0.85, "L": 0.68, "H": 0.50}
_UI = {"N": 0.85, "R": 0.62}
_CIA = {"N": 0.0, "L": 0.22, "H": 0.56}


def _round_up(v: float) -> float:
    # Round up oficial do CVSS 3.1 (precisão de 5 casas).
    int_input = int(round(v * 100000))
    if int_input % 10000 == 0:
        return int_input / 100000.0
    return (math.floor(int_input / 10000) + 1) / 10.0


def parse_vector(vector: str) -> dict:
    vector = vector.strip()
    if vector.startswith("CVSS:3.1/"):
        vector = vector[len("CVSS:3.1/"):]
    elif vector.startswith("CVSS:3.0/"):
        vector = vector[len("CVSS:3.0/"):]
    metrics = {}
    for part in vector.split("/"):
        if not part:
            continue
        k, _, val = part.partition(":")
        metrics[k.upper()] = val.upper()
    for req in ("AV", "AC", "PR", "UI", "S", "C", "I", "A"):
        if req not in metrics:
            raise ValueError(f"métrica CVSS ausente: {req}")
    return metrics


def cvss31_base_score(vector: str) -> float:
    m = parse_vector(vector)
    av, ac, ui, s = _AV[m["AV"]], _AC[m["AC"]], _UI[m["UI"]], m["S"]
    pr = (_PR_C if s == "C" else _PR_U)[m["PR"]]
    c, i, a = _CIA[m["C"]], _CIA[m["I"]], _CIA[m["A"]]
    isc_base = 1 - ((1 - c) * (1 - i) * (1 - a))
    if s == "U":
        isc = isc_base
        impact = 6.42 * isc
    else:
        # Impacto S:C conforme spec FIRST, com ISC = isc_base.
        impact = 7.52 * (isc_base - 0.029) - 3.25 * ((isc_base - 0.02) ** 15)
    exploitability = 8.22 * av * ac * pr * ui
    if impact <= 0:
        return 0.0
    if s == "U":
        return _round_up(min(impact + exploitability, 10))
    return _round_up(min(1.08 * (impact + exploitability), 10))


def severity_for_score(score: float) -> str:
    if score <= 0:
        return "Informativo"
    if score < 4.0:
        return "Baixo"
    if score < 7.0:
        return "Médio"
    if score < 9.0:
        return "Alto"
    return "Crítico"


SEVERITIES = ["Informativo", "Baixo", "Médio", "Alto", "Crítico"]
