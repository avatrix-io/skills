# /// script
# requires-python = ">=3.10"
# ///
"""Avisa se saiu versão nova da skill. Uso: uv run versao.py
Consulta no máximo 1 vez por dia, com limite de 3 s, e só lê o arquivo público VERSION. Sem novidade ou sem rede: não diz nada."""
import re, time, urllib.request
from pathlib import Path
SKILL = Path(__file__).resolve().parent.parent
URL = 'https://raw.githubusercontent.com/avatrix-io/skills/main/skills/modelar-ads/VERSION'
GUARDA = Path.home() / '.avatrix' / 'modelar-ads-versao.txt'


def numero(v): return tuple(int(x) for x in v.split('.'))


def publicada():
    try:
        quando, v = GUARDA.read_text().split()
        if time.time() - float(quando) < 86400: return v
    except Exception:
        pass
    v = urllib.request.urlopen(URL, timeout=3).read(40).decode().strip()
    if not re.fullmatch(r'\d+(\.\d+)*', v): raise ValueError('não é versão')
    GUARDA.parent.mkdir(exist_ok=True); GUARDA.write_text(f'{time.time()} {v}')
    return v


try:
    minha, nova = (SKILL / 'VERSION').read_text().strip(), publicada()
    if numero(nova) > numero(minha):
        print(f'Saiu a modelar-ads v{nova} (você tem a v{minha}). Pra atualizar, escreva: atualiza a modelar-ads')
except Exception:
    pass
