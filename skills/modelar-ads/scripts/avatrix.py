"""Geração pela Avatrix: a pessoa nova, as cenas falando e os b-rolls.
A chave vem da variável de ambiente AVATRIX_API_KEY ou do ~/.avatrix/modelar-ads.env. Nunca é impressa."""
import json, mimetypes, os, sys, time, urllib.error, urllib.request, uuid
from pathlib import Path

API = 'https://avatrix.io/api/v1'
CONFIG = Path.home() / '.avatrix' / 'modelar-ads.env'
UA = 'Mozilla/5.0'           # sem User-Agent de navegador a Cloudflare barra o pedido
LIMITE_ARQUIVO = 20 * 1024 * 1024


class Erro(RuntimeError):
    """Recusa da Avatrix ou geração que falhou (a Avatrix devolve os créditos de geração que falha)."""


def chave():
    k = os.environ.get('AVATRIX_API_KEY', '').strip()
    if not k and CONFIG.exists():
        for linha in CONFIG.read_text(encoding='utf-8').splitlines():
            if linha.strip().startswith('AVATRIX_API_KEY='):
                k = linha.split('=', 1)[1].strip().strip('"').strip("'")
    if not k or 'COLE_SUA_CHAVE' in k:
        sys.exit('Falta a chave da Avatrix. Rode o chaves.py (abre o arquivo pra colar a chave) e tente de novo. Nada foi gerado.')
    return k


def _pedir(caminho, corpo=None, cabecalhos=None, dados=None, prazo=120):
    h = {'Authorization': 'Bearer ' + chave(), 'User-Agent': UA, **(cabecalhos or {})}
    if corpo is not None: dados = json.dumps(corpo).encode(); h['Content-Type'] = 'application/json'
    try:
        with urllib.request.urlopen(urllib.request.Request(f'{API}/{caminho}', data=dados, headers=h), timeout=prazo) as r:
            return json.load(r)['data']
    except urllib.error.HTTPError as e:
        texto = e.read().decode('utf-8', 'replace')
        try: msg = json.loads(texto)['error']['message']
        except Exception: msg = texto[:200]
        erro = Erro(f'Avatrix recusou ({e.code}): {msg}'); erro.codigo = e.code
        raise erro from None


# ---------- custo (grátis) ----------
def cotar(operacao, parametros):
    """Créditos que a Avatrix vai cobrar, pela tabela dela na hora."""
    q = _pedir('quotes', {'operation': operacao, 'parameters': parametros})
    if not q.get('available'): sys.exit(f'A Avatrix não está vendendo esse pedido agora: {parametros}. Nada foi gerado.')
    return q['credits']


def saldo():
    """Créditos da conta (None se a chave não tiver permissão de ler o saldo)."""
    try:
        return _pedir('credits')['balance']
    except Exception:
        return None


def confirmar_gasto(creditos, sim):
    print(f'Custo: {creditos} créditos da Avatrix.', flush=True)
    s = saldo()
    s = s if isinstance(s, (int, float)) else None
    if s is not None: print(f'Saldo na Avatrix: {s} créditos.', flush=True)
    if not sim:
        print('Nada foi gerado. Mostre o custo pra pessoa e, com o ok dela, rode de novo com --sim.')
        sys.exit(0)
    if s is not None and s < creditos: sys.exit('Saldo insuficiente na Avatrix. Nada foi gerado.')


# ---------- geração ----------
def subir(arquivo):
    """Sobe uma foto e devolve o id dela na Avatrix."""
    p = Path(arquivo); dados = p.read_bytes()
    if len(dados) > LIMITE_ARQUIVO: sys.exit(f'{p.name} passa de 20 MB, o limite da Avatrix.')
    b = uuid.uuid4().hex; tipo = mimetypes.guess_type(p.name)[0] or 'image/png'
    corpo = (f'--{b}\r\nContent-Disposition: form-data; name="purpose"\r\n\r\nreference\r\n'
             f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="foto{p.suffix}"\r\n'
             f'Content-Type: {tipo}\r\n\r\n').encode() + dados + f'\r\n--{b}--\r\n'.encode()
    d = _pedir('files', dados=corpo, cabecalhos={'Content-Type': f'multipart/form-data; boundary={b}'}, prazo=300)
    return (d.get('file') or d)['id']


def criar(rota, corpo):
    """Cria a geração. A mesma Idempotency-Key em todo reenvio: se a resposta se perder no caminho, não cobra duas vezes."""
    idem = {'Idempotency-Key': str(uuid.uuid4())}
    for t in range(4):
        try:
            d = _pedir(f'generate/{rota}', corpo, idem)
            return d.get('taskId') or d.get('id') or (d.get('task') or {}).get('id')
        except Erro as e:
            if getattr(e, 'codigo', 0) not in (429, 502, 503, 504) or t == 3: raise
        except (urllib.error.URLError, TimeoutError):
            if t == 3: raise Erro('sem resposta da Avatrix')
        time.sleep(15 * (t + 1))


def esperar(tid, limite=1800):
    t0 = time.time()
    while time.time() - t0 < limite:
        try:
            d = _pedir(f'tasks/{tid}', prazo=60)
        except Exception as e:
            if getattr(e, 'codigo', 0) in (401, 403, 404): raise TimeoutError(f'não consegui acompanhar a geração {tid}: {e}')
            time.sleep(10); continue
        if d['status'] == 'completed' and d.get('resultUrl'): return d
        if d['status'] in ('failed', 'refunded', 'canceled', 'cancelled'):
            raise Erro(f"a geração falhou: {d.get('errorMessage') or d.get('error') or 'sem motivo'} (créditos devolvidos)")
        time.sleep(6)
    raise TimeoutError(f'a geração {tid} passou de 30 min. Não gere de novo: ela ainda pode terminar na conta da Avatrix.')


def tarefa(rota, corpo, tentativas=2):
    """Cria, espera e devolve (url, créditos cobrados). Tenta mais uma vez só se a geração falhar (a Avatrix devolve os créditos)."""
    for t in range(tentativas):
        tid = criar(rota, corpo)
        try:
            d = esperar(tid)
            return d['resultUrl'], d.get('creditsUsed') or 0
        except Erro as e:
            if t == tentativas - 1: raise
            print('  tentando de novo:', e, flush=True); time.sleep(20)
