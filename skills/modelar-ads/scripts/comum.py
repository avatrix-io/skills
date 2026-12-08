"""Funções usadas por todos os scripts: download, projeto, ffmpeg, transcrição grátis e fonte."""
import json, re, shutil, subprocess, sys, urllib.request
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
FONTE = str(SKILL / 'assets' / 'fonts' / 'Montserrat.ttf')
CONFIG = Path.home() / '.avatrix' / 'modelar-ads.env'   # fora da pasta da skill: atualizar não apaga as chaves


def baixar(url, arquivo):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=600) as r, open(arquivo, 'wb') as f: shutil.copyfileobj(r, f)
    print('  salvo', Path(arquivo).name, flush=True)


# ---------- projeto ----------
def projeto(pasta):
    p = Path(pasta) / 'projeto.json'
    if not p.exists(): sys.exit(f'Não achei {p}. Copie o modelo referencias/projeto_exemplo.json pra pasta do projeto e preencha.')
    return json.loads(p.read_text(encoding='utf-8'))


def salvar_json(obj, arquivo):
    Path(arquivo).write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding='utf-8')


# ---------- ffmpeg ----------
def run(cmd):
    subprocess.run([str(x) for x in cmd], check=True)


def duracao(f):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)], capture_output=True, text=True).stdout
    return float(out.strip() or 0)


def dur_stream(f, s):
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', f'{s}:0', '-show_entries', 'stream=duration', '-of', 'csv=p=0', str(f)],
                         capture_output=True, text=True).stdout.strip()
    return float(out) if out and out != 'N/A' else duracao(f)


def opcao_filtro_arquivo():
    """ffmpeg 7+ lê o filtro de arquivo com -/filter_complex; versões antigas usam -filter_complex_script."""
    v = subprocess.run(['ffmpeg', '-version'], capture_output=True, text=True).stdout
    m = re.search(r'version n?(\d+)', v)
    return '-/filter_complex' if m and int(m.group(1)) >= 7 else '-filter_complex_script'


def caminho_concat(p):
    """Caminho dentro de lista do ffmpeg (concat): barras normais e aspa simples escapada, funciona no Windows e no Mac."""
    return Path(p).resolve().as_posix().replace("'", "'\\''")


def cortes_de_cena(video, limiar=0.25):
    """Instantes (s) em que a imagem troca de cena."""
    r = subprocess.run(['ffmpeg', '-v', 'info', '-i', str(video), '-vf', f"select='gt(scene,{limiar})',showinfo", '-an', '-f', 'null', '-'],
                       capture_output=True, text=True, encoding='utf-8', errors='ignore').stderr
    return sorted(float(x) for x in re.findall(r'pts_time:([0-9.]+)', r))


# ---------- transcrição (grátis, roda no computador) ----------
_MODELO = None


def audio_16k(arquivo):
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(arquivo), '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def transcrever(arquivo, idioma=None, prompt=None):
    """Palavras com tempo: [{'w','s','e'}]. Usa o Whisper 'small' local (sem custo). idioma=None detecta sozinho."""
    global _MODELO
    from faster_whisper import WhisperModel
    if _MODELO is None: _MODELO = WhisperModel('small', device='cpu', compute_type='int8')
    seg, info = _MODELO.transcribe(audio_16k(arquivo), language=idioma, word_timestamps=True, initial_prompt=prompt)
    pal = [{'w': w.word.strip(), 's': round(w.start, 3), 'e': round(w.end, 3)} for s in seg for w in s.words]
    return pal, info.language


def normalizar(s):
    import unicodedata
    s = unicodedata.normalize('NFKD', s.lower())
    return ''.join(c for c in s if c.isalnum() or c == ' ').split()


# ---------- fonte ----------
def fonte(tam, peso='ExtraBold'):
    from PIL import ImageFont
    f = ImageFont.truetype(FONTE, int(tam))
    try: f.set_variation_by_name(peso)       # a Montserrat é variável: sem isso sai fininha
    except Exception: pass
    return f
