"""Módulo E — FRAUD INVESTIGATION: casos, denúncias, padrões e score heurístico.

Separação explícita: fato comprovado x suspeita. Score é heurística de triagem,
não prova de fraude.
"""
import re

# (indicador, peso, descrição)
INDICATORS = [
    ("promessa_rentabilidade", 25, "Promessa de rentabilidade garantida/irreal"),
    ("saque_condicionado_deposito", 25, "Saque condicionado a novo depósito/taxa"),
    ("sem_cnpj_ou_dados_empresa", 10, "Sem CNPJ/dados da empresa identificáveis"),
    ("dominio_recente", 10, "Domínio criado recentemente"),
    ("sem_canal_oficial", 10, "Sem canal oficial de suporte verificável"),
    ("pressao_tempo", 10, "Pressão de tempo/urgência para depositar"),
    ("reclamacoes_publicas", 15, "Reclamações públicas de não pagamento"),
    ("copia_marca_conhecida", 15, "Imita marca/instituição conhecida"),
    ("pagamento_cripto_apenas", 10, "Aceita apenas cripto/Pix para pessoa física"),
    ("bonus_irreal", 10, "Bônus de boas-vindas irreal"),
]


def fraud_score(indicator_keys) -> dict:
    known = {k: (w, d) for k, w, d in INDICATORS}
    hits = [{"key": k, "weight": known[k][0], "description": known[k][1]}
            for k in indicator_keys if k in known]
    score = min(100, sum(h["weight"] for h in hits))
    level = ("baixo" if score < 25 else "moderado" if score < 50
             else "alto" if score < 75 else "muito alto")
    return {"score": score, "level": level, "indicators": hits,
            "note": "Score heurístico de triagem. Não é prova de fraude; "
                    "conclusão exige fatos comprovados com fonte."}


def detect_text_indicators(text: str) -> list[str]:
    """Detecta indicadores em texto público (página/anúncio) — apenas sinalização."""
    t = (text or "").lower()
    found = []
    if re.search(r"(rentabilidade|lucro) (garantid|certo)|ganhe \d+% ao dia|dobre seu dinheiro", t):
        found.append("promessa_rentabilidade")
    if re.search(r"(deposite|pague a taxa).{0,40}(saque|liberar)", t):
        found.append("saque_condicionado_deposito")
    if re.search(r"(só hoje|últimas vagas|restam \d+ minutos|oferta expira)", t):
        found.append("pressao_tempo")
    if re.search(r"bônus de (100|200|500)%", t):
        found.append("bonus_irreal")
    return found


def split_facts_suspicions(complaints: list[dict]) -> dict:
    return {"fatos_comprovados": [c for c in complaints if c.get("kind") == "fato"],
            "suspeitas": [c for c in complaints if c.get("kind") == "suspeita"]}
