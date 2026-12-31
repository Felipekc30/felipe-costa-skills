#!/usr/bin/env python3
"""Build de episodio documental com CLIPE REAL como cena-base.

Padrao (o usuário, 2026-12-22): video enviado por ele entra como cena-base
real do episodio (abertura + fechamento), completado com cenas vivas
(cenas_vivas.py) no mesmo espirito — personagem/objeto em primeiro
plano com presenca, camera viajando, fundo vivo em camadas.
Formato aprovado: 90s, 1080x1920, voz avocado_v2:vdc_2561_pt_br,
legendas amarelas, capa embutida, convite final, audio em dois passos
com verificacao no arquivo final (bug do ep.3).

Uso: build_episodio_clipe.py <pasta_do_episodio>
A pasta contem work/config.py com: TITULO_TOPO, TITULO, CAPA_LINHAS,
ROTEIRO (texto falado), CHUNKS (legendas com {y}...{/y} = amarelo),
CENAS (4 imagens vivas: img, particulas, cor, impacto, tremor, flash),
CLIPE_DUR (duracao de cada cena de clipe; 2 cenas de clipe + 4 vivas
somam 94s para fechar 90s apos 5 transicoes de 0.8s).
"""
import importlib.util
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cenas_vivas import TRANSICOES, render_cena

EP = sys.argv[1]
W = os.path.join(EP, "work")
spec = importlib.util.spec_from_file_location("config", os.path.join(W, "config.py"))
cfg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cfg)

DUR_VIVA = (94.0 - 2 * cfg.CLIPE_DUR) / 4


def run(cmd):
    print("+", " ".join(cmd[:6]), "...", flush=True)
    subprocess.run(cmd, check=True)


def dur_of(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


# --- narracao (voz fixa da serie) ---
narr = os.path.join(W, "narracao.mp3")
if not os.path.exists(narr):
    with open(os.path.join(W, "roteiro.txt"), "w", encoding="utf-8") as f:
        f.write(cfg.ROTEIRO + "\n")
    subprocess.run(["/opt/hatch/bin/tts", "speak", "--voice",
                    "avocado_v2:vdc_2561_pt_br", "--language", "pt_BR",
                    "--speed", "71", "--output", narr, "--text-stdin"],
                   input=cfg.ROTEIRO.encode(), check=True)
narr_dur = dur_of(narr)
ATEMPO = narr_dur / 88.4
print(f"narracao {narr_dur:.2f}s atempo {ATEMPO:.5f}", flush=True)

# --- cenas de clipe real (abertura trecho inicial, fechamento trecho
#     final invertido = movimento novo, camera viajando de volta) ---
clipe = os.path.join(W, "clipe-referencia.mp4")
clipe_dur = dur_of(clipe)


def cena_clipe(out, trecho):
    if os.path.exists(out):
        print(out, "exists, skipping", flush=True)
        return
    if trecho == "inicio":
        ss, seg = 0.0, clipe_dur * 0.62
        extra = ""
    else:
        seg = clipe_dur * 0.62
        ss = clipe_dur - seg
        extra = ",reverse"
    fator = cfg.CLIPE_DUR / seg  # slow motion cinematografico
    vf = (f"trim=start={ss:.2f}:duration={seg:.2f},setpts=PTS-STARTPTS{extra},"
          f"setpts={fator:.4f}*PTS,fps=30,scale=1080:1920:flags=lanczos,"
          f"eq=saturation=1.06:brightness='0.015*sin(2*PI*t/3.2)':eval=frame,"
          f"vignette=PI/5,format=yuv420p")
    run(["ffmpeg", "-y", "-v", "error", "-i", clipe, "-vf", vf,
         "-frames:v", str(int(cfg.CLIPE_DUR * 30)), "-an",
         "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", out])


def cena_viva(i_cena):
    i, (img, part, cor, imp, tremor, flash, push) = i_cena
    out = os.path.join(W, f"scene{i}.mp4")
    if os.path.exists(out):
        print(out, "exists, skipping", flush=True)
        return
    render_cena(os.path.join(W, img), out, dur=DUR_VIVA, particulas=part,
                cor_brilho=cor, impacto_em=imp, tremor=tremor, flash=flash,
                push=push, seed=23 + i * 17,
                pan=(0.014 if i % 2 else -0.014, -0.010),
                respiracao=0.06)
    print(f"scene{i} viva pronta", flush=True)


# ordem: clipe, 4 vivas, clipe
jobs = [(lambda: cena_clipe(os.path.join(W, "scene0.mp4"), "inicio")),
        (lambda: cena_clipe(os.path.join(W, "scene5.mp4"), "fim"))]
with ThreadPoolExecutor(max_workers=3) as ex:
    futs = [ex.submit(j) for j in jobs]
    futs += [ex.submit(cena_viva, (i + 1, c)) for i, c in enumerate(cfg.CENAS)]
    for f in futs:
        f.result()

# --- transicoes com energia ---
inputs, fc = [], []
for i in range(6):
    inputs += ["-i", os.path.join(W, f"scene{i}.mp4")]
durs = [cfg.CLIPE_DUR] + [DUR_VIVA] * 4 + [cfg.CLIPE_DUR]
prev, off = "0:v", durs[0] - 0.8
for i in range(1, 6):
    out = f"xf{i}"
    fc.append(f"[{prev}][{i}:v]xfade=transition={TRANSICOES[i-1]}"
              f":duration=0.8:offset={off:.3f}[{out}]")
    prev, off = out, off + durs[i] - 0.8
if not os.path.exists(os.path.join(W, "video_nosub.mp4")):
    run(["ffmpeg", "-y", "-v", "error"] + inputs +
        ["-filter_complex", ";".join(fc), "-map", f"[{prev}]",
         "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
         os.path.join(W, "video_nosub.mp4")])

# --- trilha grave da serie ---
run(["ffmpeg", "-y", "-v", "error",
     "-f", "lavfi", "-i", "sine=frequency=55:duration=90",
     "-f", "lavfi", "-i", "sine=frequency=82.41:duration=90",
     "-f", "lavfi", "-i", "sine=frequency=110:duration=90",
     "-f", "lavfi", "-i", "sine=frequency=220:duration=90",
     "-f", "lavfi", "-i", "anoisesrc=color=brown:duration=90",
     "-filter_complex",
     "[0]volume=0.5[t0];[1]volume=0.35[t1];[2]volume=0.25[t2];[3]volume=0.06[t3];"
     "[4]lowpass=f=180,volume=0.10[t4];"
     "[t0][t1][t2][t3][t4]amix=inputs=5:normalize=0,tremolo=f=0.15:d=0.35,"
     "volume=0.16,afade=t=in:st=0:d=2,afade=t=out:st=86:d=4[music]",
     "-map", "[music]", "-c:a", "libmp3lame", "-q:a", "4",
     os.path.join(W, "musica.mp3")])

# --- legendas amarelas ---
Y, R = r"{\c&H00FFFF&}", r"{\c&HFFFFFF&}"


def fmt(t):
    return f"{int(t//3600)}:{int((t%3600)//60):02d}:{t%60:05.2f}"


chunks = [c.replace("{y}", Y).replace("{/y}", R) for c in cfg.CHUNKS]
import re as _re
weights = [len(_re.sub(r"\{[^}]*\}", "", c)) + 4 for c in chunks]
total, cues, t = sum(weights), [], 0.6
for c, w in zip(chunks, weights):
    d = 88.4 * w / total
    cues.append(f"Dialogue: 0,{fmt(t)},{fmt(t+d-0.06)},Sub,,0,0,0,,{c}")
    t += d

ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,DejaVu Sans,46,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,2.5,1,2,70,70,235,1
Style: Title,DejaVu Sans,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,3,1,8,60,60,330,1
Style: EndCard,DejaVu Sans,72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,3,1,8,60,60,520,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + (f"Dialogue: 0,0:00:00.30,0:00:03.00,Title,,0,0,0,,"
       f"{{\\fad(200,200)\\fs30}}{cfg.TITULO_TOPO}\\N"
       f"{{\\c&H00FFFF&\\fs46}}{cfg.TITULO}\n"
       "Dialogue: 1,0:01:25.00,0:01:29.60,EndCard,,0,0,0,,"
       "{\\fad(300,300)\\c&H00FFFF&}SIGA o usuário COSTA\\N"
       "{\\c&HFFFFFF&\\fs44}PARA O PRÓXIMO EPISÓDIO\n"
       ) + "\n".join(cues) + "\n"
with open(os.path.join(W, "legendas.ass"), "w", encoding="utf-8") as f:
    f.write(ass)

# --- audio seguro em dois arquivos + verificacao ---
run(["ffmpeg", "-y", "-v", "error", "-i", narr,
     "-af", f"atempo={ATEMPO:.5f},adelay=600|600,apad=whole_dur=90",
     "-t", "90", "-c:a", "aac", "-b:a", "192k",
     os.path.join(W, "narracao_proc.m4a")])
run(["ffmpeg", "-y", "-v", "error",
     "-i", os.path.join(W, "narracao_proc.m4a"),
     "-i", os.path.join(W, "musica.mp3"),
     "-filter_complex",
     "[0:a][1:a]amix=inputs=2:normalize=0:duration=first,"
     "aresample=44100,afade=t=out:st=88:d=2[aout]",
     "-map", "[aout]", "-t", "90", "-c:a", "aac", "-b:a", "192k",
     os.path.join(W, "audio-mix.m4a")])


def audio_check(path):
    import json
    r = subprocess.run(["ffprobe", "-v", "error", "-count_frames",
                        "-select_streams", "a:0",
                        "-show_entries", "stream=nb_read_frames,duration",
                        "-of", "json", path],
                       capture_output=True, text=True, check=True)
    info = json.loads(r.stdout)["streams"][0]
    frames = int(info["nb_read_frames"])
    r2 = subprocess.run(["ffmpeg", "-i", path, "-af", "volumedetect",
                         "-vn", "-sn", "-dn", "-f", "null", "/dev/null"],
                        capture_output=True, text=True)
    mean = None
    for line in r2.stderr.splitlines():
        if "mean_volume" in line:
            mean = float(line.split("mean_volume:")[1].split("dB")[0].strip())
    print(f"AUDIO CHECK {os.path.basename(path)}: frames={frames} "
          f"dur={info['duration']} mean={mean} dB", flush=True)
    if frames < 3800 or mean is None or mean < -30:
        raise SystemExit(f"ABORT audio: frames={frames} mean={mean}")
    return frames, mean


audio_check(os.path.join(W, "audio-mix.m4a"))
run(["ffmpeg", "-y", "-v", "error",
     "-i", os.path.join(W, "video_nosub.mp4"),
     "-i", os.path.join(W, "audio-mix.m4a"),
     "-filter_complex",
     "[0:v]ass=" + os.path.join(W, "legendas.ass").replace(":", "\\:") + "[vout]",
     "-map", "[vout]", "-map", "1:a", "-t", "90",
     "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
     "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "copy",
     "-movflags", "+faststart",
     os.path.join(W, "video_final_sem_capa.mp4")])
audio_check(os.path.join(W, "video_final_sem_capa.mp4"))

# --- capa embutida a partir de frame do clipe real ---
draws = ["scale=720:1280"]
y = 95
for texto, tam, cor in cfg.CAPA_LINHAS:
    draws.append(
        f"drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        f":text='{texto}':fontsize={tam}:fontcolor={cor}:borderw=3"
        f":bordercolor=black:x=(w-text_w)/2:y={y}")
    y += tam + 18
run(["ffmpeg", "-y", "-v", "error", "-ss", str(cfg.CAPA_T), "-i", clipe,
     "-vf", ",".join(draws), "-frames:v", "1", "-q:v", "2",
     os.path.join(W, "capa.jpg")])
final = os.path.join(EP, cfg.ARQUIVO_FINAL)
run(["ffmpeg", "-y", "-v", "error",
     "-i", os.path.join(W, "video_final_sem_capa.mp4"),
     "-i", os.path.join(W, "capa.jpg"),
     "-map", "0", "-map", "1", "-c", "copy",
     "-disposition:v:1", "attached_pic", "-movflags", "+faststart", final])
audio_check(final)
leve = final.replace(".mp4", "-leve.mp4")
run(["ffmpeg", "-y", "-v", "error", "-i", final,
     "-map", "0:v:0", "-map", "0:a", "-vf", "scale=540:960",
     "-c:v", "libx264", "-crf", "26", "-preset", "veryfast",
     "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", leve])
print("BUILD DONE", final)
