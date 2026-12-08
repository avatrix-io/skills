# /// script
# requires-python = ">=3.10,<3.13"
# ///
"""Passo 5 (opcional): gera os b-rolls por IA, imitando os do anúncio original (texto -> imagem -> vídeo de 6 s), pela Avatrix:
a imagem no GPT Image 2.6 Sunburst e o vídeo, sem fala, no Avatar Pro. A chave vem da variável de ambiente AVATRIX_API_KEY.
Lê a lista "brolls" do projeto.json (campo "gerar" de cada um).
Campos de "gerar": "imagem" (descrição) e "movimento"; opcionais:
  "foto": imagem já pronta do projeto (ex.: a outra pessoa do anúncio reagindo) - pula a geração da imagem;
  "referencias": imagens do projeto pra imagem seguir (ex.: um quadro do original + a pessoa escolhida) - a 1ª é a mais importante;
  "segundos" (6; de 5 a 15). O vídeo sai sempre em pé, 672x1216 ("resolucao" não muda nada aqui).
Uso: uv run brolls.py <pasta> [--sim] [nome ...]
Custo: cotado na Avatrix na hora (~16 créditos por b-roll de 6 s: imagem 4 + vídeo 12)."""
import concurrent.futures as cf, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import avatrix, comum

args = [a for a in sys.argv[1:] if not a.startswith('--')]
SIM = '--sim' in sys.argv
pasta = Path(args[0]); P = comum.projeto(pasta); so = args[1:]
B = pasta / 'brolls'; B.mkdir(exist_ok=True)
lista = [b for b in P.get('brolls', []) if b.get('gerar') and (not so or b['nome'] in so)]
if not lista: sys.exit('Nenhum b-roll com "gerar" no projeto.json.')
# b-roll é outra cena: NÃO herda a "camera" da pessoa (senão aparece tripé, celular e o cenário dela dentro do b-roll)
REAL = ('Realistic real-life footage, like a high-quality stock video clip, no tripods, no phones or cameras in the scene unless described, '
        + 'natural skin texture, true-to-life colors, natural light, '
        'no CGI look, no plastic skin, no subtitles, no watermark.')
for b in lista: print(f"{b['nome']}: {b['gerar']['imagem'][:90]}")
IMAGEM = {'model': 'gpt-image-2.6-sunburst', 'quality': '1K', 'aspectRatio': '9:16'}
VIDEO = {'model': 'avatrix-avatar-pro', 'creativeDetailMode': 'ref_images', 'quality': '720p', 'aspectRatio': '9:16'}
# esta frase, igualzinha, é o que faz o Avatar Pro travar o som em silêncio (sem ela, ele inventa fala)
MUDO = 'Nobody speaks in this video: only ambience and action sounds, no voice, no music, no subtitles, text, watermark or logo.'


def segundos(g): return min(15, max(5, int(g.get('segundos', 6))))


preco_img = {n: avatrix.cotar('image.generate', {**IMAGEM, 'referenceCount': n}) for n in {len(b['gerar'].get('referencias', [])) for b in lista if not b['gerar'].get('foto')}}
preco_vid = {d: avatrix.cotar('video.generate', {**VIDEO, 'duration': d, 'referenceCount': 1}) for d in {segundos(b['gerar']) for b in lista}}
def custo(g): return (0 if g.get('foto') else preco_img[len(g.get('referencias', []))]) + preco_vid[segundos(g)]
avatrix.confirmar_gasto(sum(custo(b['gerar']) for b in lista), SIM)


def prompt_video(g):
    return ('[Shot 1]\nThe video starts exactly as <Picture 1> and keeps the same place, people, objects, framing and light. '
            f"{g['movimento']}.\nNobody talks: no one moves the lips to speak or mouths words.\n\n[Mandatory]\n{MUDO}")


def gera(b):
    g = b['gerar']; gasto = 0
    try:
        if g.get('foto'):
            img = pasta / g['foto']
        else:
            refs = [avatrix.subir(pasta / r) for r in g.get('referencias', [])]
            u, c = avatrix.tarefa('image', {**IMAGEM, 'prompt': f"{g['imagem']}. {REAL}", **({'referenceFileIds': refs} if refs else {})}); gasto += c
            img = B / f"{b['nome']}.png"; comum.baixar(u, img)
        v, c = avatrix.tarefa('video-creative', {**VIDEO, 'duration': segundos(g), 'prompt': prompt_video(g), 'referenceFileIds': [avatrix.subir(img)]}); gasto += c
        comum.baixar(v, B / f"{b['nome']}.mp4"); print(f"  {b['nome']}: {gasto} créditos da Avatrix", flush=True)
    except (RuntimeError, TimeoutError) as e:
        print(b['nome'], 'falhou:', e)


with cf.ThreadPoolExecutor(3) as ex: list(ex.map(gera, lista))
print('\nB-rolls em', B, '- confira se a imagem combina com a fala e se está bem enquadrada antes de montar.')
