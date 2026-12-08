# /// script
# requires-python = ">=3.10"
# ///
"""Abre o arquivo das chaves (~/.avatrix/modelar-ads.env) no editor de texto pra pessoa colar e salvar.
Avatrix obrigatória; ElevenLabs (trocar a voz no fim) opcional. As chaves ficam só no computador dela e nunca
passam pela conversa. Uso: uv run chaves.py"""
import os, shutil, subprocess, sys
from pathlib import Path
PASTA = Path(__file__).resolve().parent.parent / 'config'
CONFIG = Path.home() / '.avatrix' / 'modelar-ads.env'
CONFIG.parent.mkdir(exist_ok=True)
if not CONFIG.exists():  # quem veio da 1.0.0 tem as chaves na pasta da skill
    shutil.copy(PASTA / ('config.env' if (PASTA / 'config.env').exists() else 'config.env.exemplo'), CONFIG)
    if os.name != 'nt': CONFIG.chmod(0o600)
if sys.platform == 'darwin': subprocess.run(['open', '-e', str(CONFIG)])
elif os.name == 'nt': subprocess.Popen(['notepad', str(CONFIG)])
else: subprocess.run(['xdg-open', str(CONFIG)])
print('Abri o arquivo das chaves:', CONFIG)
print('1. Troque COLE_SUA_CHAVE_AQUI da primeira linha pela chave da Avatrix (avatrix.io/account/tokens -> Criar novo token). Obrigatória.')
print('2. A linha ELEVENLABS_API_KEY é opcional (trocar a voz no fim).')
print('3. Salve (Cmd+S no Mac, Ctrl+S no Windows), feche e avise o Claude.')
