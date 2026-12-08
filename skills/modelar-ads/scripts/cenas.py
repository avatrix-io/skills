# /// script
# requires-python = ">=3.10,<3.13"
# ///
"""Passo 4: gera os vídeos da pessoa nova falando o roteiro (voz e boca juntos) no Avatar Pro da Avatrix.
A chave vem da variável de ambiente AVATRIX_API_KEY. Cenas de 5 a 15 s, em pé (672x1216), ~2 créditos da Avatrix por segundo.
Os gestos vêm do "acao" de cada marcador do roteiro: descreva o gesto do original naquele trecho
(ex.: "on the word 'repetir' she raises both index fingers"), que a cena imita.
O roteiro é dividido em cenas de até ~40 palavras; todas saem da MESMA foto e com o cenário travado no prompt,
pra o fundo não mudar de uma cena pra outra.

Mais de uma pessoa ou cenário (entrevista, programa de TV, troca de cenário no fim): no meio do "roteiro" ponha um
marcador {"foto": "...", "cenario": "...", "acao": "...", "voz": "..."}; ele vale pras frases seguintes e nenhuma cena
junta frases de antes e depois dele. "inteira": true no marcador = a cena entra sem nenhum corte de pausa na montagem
(cena com ação sem fala, ex.: ela se senta e tira o fone); vale só pra primeira cena depois do marcador.

Uso: uv run cenas.py <pasta> [--sim] [n1 n2 ...]
  sem números = todas as cenas; com números = só essas (pra refazer uma que saiu errada).
Custo: cotado na Avatrix na hora (~2 créditos por segundo)."""
import concurrent.futures as cf, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import avatrix, comum

args = [a for a in sys.argv[1:] if not a.startswith('--')]
SIM = '--sim' in sys.argv
pasta = Path(args[0]); P = comum.projeto(pasta); so = [int(x) for x in args[1:]]
C = pasta / 'cenas'; C.mkdir(exist_ok=True)
PPS = P.get('palavras_por_segundo', 2.9)      # ritmo da fala: espanhol ~3,1 | português ~2,9 | inglês ~2,7
MAXW = P.get('max_palavras_cena', 40)
PEDIDO = {'model': 'avatrix-avatar-pro', 'creativeDetailMode': 'ref_images', 'quality': '720p', 'aspectRatio': '9:16'}
IDIOMA = {'pt': 'Portuguese', 'es': 'Spanish', 'en': 'English', 'fr': 'French', 'it': 'Italian', 'de': 'German'}.get(
    str(P.get('idioma', 'pt'))[:2].lower()) or P.get('idioma_fala', 'Portuguese')

ctx = {'foto': P.get('foto'), 'cenario': P.get('cenario'), 'acao': None, 'voz': P.get('voz'), 'inteira': False}
cenas, cur, ctx_cenas = [], [], []
for f in P['roteiro']:
    if isinstance(f, dict):                    # marcador: troca pessoa/cenário a partir daqui
        if cur: cenas.append(cur); ctx_cenas.append(dict(ctx)); cur = []
        ctx['inteira'] = False; ctx.update({k: v for k, v in f.items() if not k.startswith('_')}); continue
    if cur and sum(len(x.split()) for x in cur) + len(f.split()) > MAXW: cenas.append(cur); ctx_cenas.append(dict(ctx)); cur = []; ctx['inteira'] = False
    cur.append(f)
if cur: cenas.append(cur); ctx_cenas.append(dict(ctx))
cenas = [' '.join(c) for c in cenas]
comum.salvar_json([{'fala': c, **x} for c, x in zip(cenas, ctx_cenas)], C / 'cenas.json')
CAMERA = P.get('camera')


def dur(c):     # folga pra não cortar a última palavra (cena longa: a IA fala mais devagar)
    n = len(c.split()); return min(15, max(6, math.ceil(n / PPS) + (2 if n > 30 else 1)))


def prompt(c, x):
    if CAMERA:      # gravação "de verdade" que não é celular (programa de TV, podcast...): câmera parada no tripé
        filme = (f'Real footage from {CAMERA}, camera fixed on a tripod. This person {x.get("acao") or "talks to the camera"}, '
                 f'{P.get("estilo", "natural and confident")}, natural hand gestures, small natural head movements, real skin texture, no beauty filter. '
                 'Only this person speaks; nobody else talks. ')
    else:
        filme = (f'Real smartphone front-camera video of this person talking straight to the camera, {P.get("estilo", "casual, confident and friendly")}, '
                 f'{x.get("acao") or "natural expressive hand gestures in front of the chest"}, small natural head movements, '
                 'slight handheld camera shake, realistic skin, no beauty filter. Only this person speaks. ')
    # formato do Avatar Pro: só o que está dentro de <d> é falado; o resto é direção de cena, em inglês
    fala = c.replace('"', "'")
    return ('<Subject 1> is the person in <Picture 1>, keeping exactly the same face, hair, skin, body and clothes.\n'
            f'<Subject 1>, S1 is always this speaker. S1 always uses one fixed voice: {x.get("voz") or "warm and confident"}, '
            f'native {P.get("idioma_fala", "Brazilian Portuguese")}, the same voice throughout.\n\n'
            '[Shot 1]\n'
            f'Same framing as <Picture 1>. Keep the exact same room and background as in <Picture 1>: {x.get("cenario") or "the same background"}. '
            'Nothing else appears in the background, the background never changes, fixed camera position and framing, same lighting. '
            + filme +
            'Natural conversational pace, lips perfectly synced with every word.\n'
            '<Subject 1> (S1) looks at the lens and says this line only once:\n'
            f'<d>[{IDIOMA}] "{fala}"</d>\n'
            'Lips closed after the line.\n\n'
            '[Mandatory]\nOnly ambience and voices; no music, subtitles, text, watermark or logo.')


alvo = so or list(range(1, len(cenas) + 1))
tot = sum(dur(cenas[i - 1]) for i in alvo)
for i in alvo: print(f'cena {i:02d}: {dur(cenas[i - 1]):2d} s | {cenas[i - 1][:90]}')
print(f'{len(alvo)} cena(s), {tot} s de vídeo no Avatar Pro.')
precos = {d: avatrix.cotar('video.generate', {**PEDIDO, 'duration': d, 'referenceCount': 1}) for d in {dur(cenas[i - 1]) for i in alvo}}
avatrix.confirmar_gasto(sum(precos[dur(cenas[i - 1])] for i in alvo), SIM)
fotos = {f: avatrix.subir(pasta / f) for f in {ctx_cenas[i - 1]['foto'] for i in alvo}}


def gera(i):
    c, x = cenas[i - 1], ctx_cenas[i - 1]
    try:
        u, creditos = avatrix.tarefa('video-creative', {**PEDIDO, 'duration': dur(c), 'prompt': prompt(c, x),
                                                        'referenceFileIds': [fotos[x['foto']]]})
        comum.baixar(u, C / f'c{i:02d}.mp4'); print(f'  cena {i}: {creditos} créditos da Avatrix', flush=True)
    except (RuntimeError, TimeoutError) as e:
        print(f'cena {i} falhou: {e}. Rode de novo só ela: cenas.py {pasta} --sim {i}')


with cf.ThreadPoolExecutor(3) as ex: list(ex.map(gera, alvo))     # 3 por vez
print('\nPronto. Agora confira com: checar.py', pasta)
