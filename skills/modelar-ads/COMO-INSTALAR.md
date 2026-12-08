# Como instalar a skill modelar-ads

Você manda um anúncio em vídeo que já vende. A skill recria ele com outra pessoa, feita por IA, falando o mesmo roteiro (ou traduzido), com a mesma edição. A pessoa, as cenas e os b-rolls saem na sua conta da **Avatrix**. Antes de gastar, ela mostra o preço e espera o seu ok.

Ela roda no computador, no **Claude Code** (a aba Code do aplicativo do Claude, ou o terminal). No site do Claude ela não funciona, porque monta o vídeo no seu computador.

## 1. Instalar
Abra o Claude Code e cole:

```text
Instala pra mim a skill modelar-ads da Avatrix. Lê e segue https://raw.githubusercontent.com/avatrix-io/skills/main/skills/modelar-ads/COMO-INSTALAR.md, a parte "Para o Claude". No fim, me diz o que eu digito pra começar.
```

## 2. A chave da Avatrix
O Claude abre um arquivo de texto pra você colar a chave:
1. Entre em https://avatrix.io/account/tokens e clique em **Criar novo token**.
2. Marque: Perfil, Tasks, Catálogo, Gerar imagem, Gerar vídeo, Ler arquivos e Gerir arquivos.
3. Copie, cole na primeira linha do arquivo, salve e escreva "pronto".

**Nunca cole a chave na conversa.** A linha do ElevenLabs é opcional (trocar a voz no fim).

## 3. Usar
Numa conversa nova, arraste o anúncio e escreva:
> modela esse anúncio

Um anúncio de 90 segundos gasta cerca de 210 créditos, mais uns 16 por b-roll gerado.

## Atualizar
Quando sai versão nova, o Claude avisa numa linha. Pra atualizar, escreva "atualiza a modelar-ads". As suas chaves continuam salvas.

## Se der problema
- "ffmpeg não encontrado": feche e abra o Claude.
- "Falta a chave": escreva "abre o arquivo das chaves".
- "Saldo insuficiente": coloque créditos na Avatrix.
- A primeira vez demora mais: ele baixa o modelo de transcrição (uns 500 MB) uma vez só.

## Para o Claude
1. Instale pelo plugin, que já traz o aviso de versão nova:
```bash
claude plugin marketplace add avatrix-io/skills    # se já existir: claude plugin marketplace update avatrix-skills
claude plugin install modelar-ads@avatrix-skills --scope user
```
   Sem o comando `claude plugin`, copie a pasta:
```bash
git clone --depth 1 https://github.com/avatrix-io/skills "${TMPDIR:-/tmp}/avatrix-skills"
mkdir -p ~/.claude/skills && cp -R "${TMPDIR:-/tmp}/avatrix-skills/skills/modelar-ads" ~/.claude/skills/
rm -rf "${TMPDIR:-/tmp}/avatrix-skills"
```
2. Se faltarem o ffmpeg ou o uv, instale com o ok da pessoa. Mac: `brew install ffmpeg uv`. Windows: `winget install Gyan.FFmpeg` e `winget install astral-sh.uv`. Linux: `sudo apt install -y ffmpeg` e `curl -LsSf https://astral.sh/uv/install.sh | sh`.
3. Siga o passo 0 do `SKILL.md`: abrir o arquivo das chaves e conferir. Não gere nada durante a instalação.
