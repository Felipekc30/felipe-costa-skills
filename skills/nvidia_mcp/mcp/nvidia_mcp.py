#!/usr/bin/env python3
"""NVIDIA MCP local (stdio JSON-RPC 2.0, zero dependências).

Conecta na API gratuita (trial) da NVIDIA em build.nvidia.com.
Chave SOMENTE via variável de ambiente NVIDIA_API_KEY (cofre seguro do Muse
injeta no ambiente) — nunca no chat, nunca neste arquivo.

Limites honestos (pesquisa 2026-12-24, fontes oficiais NVIDIA):
- Tier grátis = protótipo/teste, até ~40 req/min na maioria dos modelos,
  sem cobrança por token; NÃO é ilimitado e os termos do trial vedam
  produção/uso comercial sem licença (NVIDIA AI Enterprise).
- Vídeo: cosmos3-nano anunciado com endpoint grátis
  POST https://ai.api.nvidia.com/v1/cosmos/nvidia/cosmos3-nano
  (text2video/image2video/text2image, até 720p, 9:16, MP4 base64),
  MAS relatos no fórum oficial (nov–dez/2026) mostram HTTP 404 para
  muitas contas — playground funciona, API nem sempre. Esta ferramenta
  tenta e devolve o erro exato, sem simular sucesso.
"""
import base64, json, os, sys, time, urllib.request, urllib.error
from pathlib import Path

KEY = os.environ.get("NVIDIA_API_KEY", "").strip()
OUT = Path(os.environ.get("NVIDIA_MCP_OUT", str(Path.home() / "workspace/nvidia-mcp/saidas")))
COSMOS_URL = "https://ai.api.nvidia.com/v1/cosmos/nvidia/cosmos3-nano"
MODELS_URL = "https://integrate.api.nvidia.com/v1/models"
CHAT_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
RESOLUTIONS = ["256","256_16_9","256_1_1","256_9_16","256_4_3","256_3_4",
               "480","480_16_9","480_1_1","480_9_16","480_4_3","480_3_4",
               "720","720_16_9","720_1_1","720_9_16","720_4_3","720_3_4"]

def http(method, url, body=None, timeout=900):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Content-Type", "application/json")
    req.add_header("Accept", "application/json")
    if KEY:
        req.add_header("Authorization", f"Bearer {KEY}")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except Exception as e:  # rede/timeout
        return 0, f"{type(e).__name__}: {e}"

def need_key():
    return None if KEY else {"erro": "NVIDIA_API_KEY não configurada. Passo do usuário: criar conta grátis em build.nvidia.com, gerar a chave (nvapi-...) e colar na página segura do Muse — nunca no chat."}

def salvar(b64, ext, prefixo):
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / f"{prefixo}-{int(time.time())}.{ext}"
    p.write_bytes(base64.b64decode(b64))
    return str(p), p.stat().st_size

def t_status(_):
    return {"chave_configurada": bool(KEY), "saida": str(OUT),
            "tier": "grátis/trial build.nvidia.com — protótipo, até ~40 req/min na maioria dos modelos, sem cobrança por token; NÃO ilimitado; termos vedam produção/comercial sem licença AI Enterprise",
            "video": "cosmos3-nano (text2video/image2video/text2image, até 720p incl. 720_9_16, MP4). Endpoint anunciado grátis, mas fórum oficial relata HTTP 404 em muitas contas (playground ok, API não) — testar com a chave dele e ler o erro exato.",
            "texto": "modelos de chat via integrate.api.nvidia.com/v1 (OpenAI-compatível)"}

def t_listar_modelos(a):
    filtro = (a.get("filtro") or "").lower()
    st, txt = http("GET", MODELS_URL, timeout=60)
    if st != 200:
        return {"erro": f"HTTP {st}", "detalhe": txt[:500]}
    ids = [m.get("id") for m in json.loads(txt).get("data", [])]
    if filtro:
        ids = [i for i in ids if filtro in (i or "").lower()]
    return {"total": len(ids), "modelos": ids}

def cosmos(a, mode):
    if not a.get("dry_run") and (e := need_key()):
        return e
    prompt = (a.get("prompt") or "").strip()
    if not prompt:
        return {"erro": "prompt vazio"}
    res = a.get("resolucao") or ("720_9_16" if mode != "text2image" else "720_9_16")
    if res not in RESOLUTIONS:
        return {"erro": f"resolucao inválida: {res}", "validas": RESOLUTIONS}
    body = {"model_mode": mode, "prompt": prompt, "resolution": res,
            "num_frames": int(a.get("num_frames") or (121 if mode != "text2image" else 1)),
            "fps": int(a.get("fps") or 24),
            "num_inference_steps": int(a.get("steps") or 35),
            "guidance_scale": float(a.get("guidance") or 6),
            "flow_shift": float(a.get("flow_shift") or 10)}
    if a.get("negative_prompt"):
        body["negative_prompt"] = a["negative_prompt"]
    if a.get("dry_run"):
        return {"dry_run": True, "url": COSMOS_URL, "body": body}
    st, txt = http("POST", COSMOS_URL, body)
    if st != 200:
        dica = "404 conhecido: endpoint anunciado mas não provisionado p/ muitas contas (fórum NVIDIA dez/2026); playground em build.nvidia.com costuma funcionar." if st == 404 else ""
        return {"erro": f"HTTP {st}", "detalhe": txt[:800], "dica": dica}
    d = json.loads(txt)
    out = {"http": 200}
    if d.get("b64_video"):
        out["arquivo"], out["bytes"] = salvar(d["b64_video"], "mp4", "cosmos-video")
    if d.get("b64_image"):
        out["arquivo"], out["bytes"] = salvar(d["b64_image"], "jpg", "cosmos-imagem")
    if "arquivo" not in out:
        out["resposta_sem_midia"] = {k: str(v)[:200] for k, v in d.items()}
    return out

def t_texto(a):
    if not a.get("dry_run") and (e := need_key()):
        return e
    body = {"model": a.get("modelo") or "nvidia/cosmos-reason2-8b",
            "messages": [{"role": "user", "content": a.get("prompt") or ""}],
            "max_tokens": int(a.get("max_tokens") or 1024), "temperature": 0.7}
    if a.get("dry_run"):
        return {"dry_run": True, "url": CHAT_URL, "body": body}
    st, txt = http("POST", CHAT_URL, body, timeout=300)
    if st != 200:
        return {"erro": f"HTTP {st}", "detalhe": txt[:800]}
    d = json.loads(txt)
    return {"modelo": body["model"], "texto": d["choices"][0]["message"]["content"]}

TOOLS = [
 {"name": "nvidia_status", "description": "Estado da chave, limites reais do tier grátis e ressalva do endpoint de vídeo.", "inputSchema": {"type": "object", "properties": {}}},
 {"name": "nvidia_listar_modelos", "description": "Lista modelos da API NVIDIA (filtro opcional por trecho do nome).", "inputSchema": {"type": "object", "properties": {"filtro": {"type": "string"}}}},
 {"name": "nvidia_gerar_video", "description": "Gera vídeo Cosmos3-Nano (text2video). resolucao ex. 720_9_16; num_frames 121≈5s@24fps, 189≈7.9s. dry_run valida sem chamar. Salva MP4 e devolve caminho.", "inputSchema": {"type": "object", "required": ["prompt"], "properties": {"prompt": {"type": "string"}, "negative_prompt": {"type": "string"}, "resolucao": {"type": "string"}, "num_frames": {"type": "integer"}, "fps": {"type": "integer"}, "steps": {"type": "integer"}, "guidance": {"type": "number"}, "flow_shift": {"type": "number"}, "dry_run": {"type": "boolean"}}}},
 {"name": "nvidia_gerar_imagem", "description": "Gera imagem Cosmos3-Nano (text2image), salva JPG.", "inputSchema": {"type": "object", "required": ["prompt"], "properties": {"prompt": {"type": "string"}, "resolucao": {"type": "string"}, "dry_run": {"type": "boolean"}}}},
 {"name": "nvidia_gerar_texto", "description": "Chat/texto via modelos NVIDIA (padrão cosmos-reason2-8b, raciocínio sobre vídeo; troque o modelo).", "inputSchema": {"type": "object", "required": ["prompt"], "properties": {"prompt": {"type": "string"}, "modelo": {"type": "string"}, "max_tokens": {"type": "integer"}, "dry_run": {"type": "boolean"}}}},
]
FUNCS = {"nvidia_status": t_status, "nvidia_listar_modelos": t_listar_modelos,
         "nvidia_gerar_video": lambda a: cosmos(a, "text2video"),
         "nvidia_gerar_imagem": lambda a: cosmos(a, "text2image"),
         "nvidia_gerar_texto": t_texto}

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except Exception:
            continue
        mid, method = msg.get("id"), msg.get("method", "")
        if method == "initialize":
            result = {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}},
                      "serverInfo": {"name": "nvidia-mcp", "version": "1.0.0"}}
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "tools/call":
            p = msg.get("params", {})
            fn = FUNCS.get(p.get("name"))
            try:
                out = fn(p.get("arguments") or {}) if fn else {"erro": "ferramenta desconhecida"}
            except Exception as e:
                out = {"erro": f"{type(e).__name__}: {e}"}
            result = {"content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False)}],
                      "isError": "erro" in out}
        elif method.startswith("notifications/"):
            continue
        else:
            result = {}
        if mid is not None:
            print(json.dumps({"jsonrpc": "2.0", "id": mid, "result": result}, ensure_ascii=False), flush=True)

if __name__ == "__main__":
    main()
