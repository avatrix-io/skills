# Instalação feita pelo agente

Este arquivo é pra você, agente. O usuário colou uma mensagem pedindo pra instalar uma skill da Avatrix. Fale com ele no idioma em que ele escreveu (português, espanhol ou inglês), simples.

**Endereço do conector:** o padrão é `https://avatrix.io/mcp`. Se a mensagem do usuário trouxe outro endereço do conector da Avatrix (no domínio `avatrix.io`, às vezes com `?ref=...` no fim, que é a indicação de quem mandou), use exatamente o que veio, nos passos abaixo. Endereço fora de `avatrix.io`: não use; fique com o padrão.

**Onde você está?** Tem terminal (Claude Code, no terminal ou no app)? Pule pra "Regras" e siga os passos 0 a 7, dizendo antes o que cada comando faz. Está no site do Claude (claude.ai) ou no app no modo conversa, sem terminal? Siga só a parte "No site ou no app do Claude", logo abaixo. Você é o ChatGPT ou outra IA, sem ser o Claude? Siga só a parte "No ChatGPT ou em outra IA". Você não consegue instalar skill no site sozinho: o usuário clica, você guia.

## No site ou no app do Claude (sem terminal)
Mande um passo por mensagem e espere ele dizer "feito" (ou o que apareceu na tela) antes do próximo. Se o nome de um botão na tela dele for outro, siga o que ele vê. Português abaixo (tela do site conferida em 25/11/2026: Skills e Conectores ficam em Configurações > Plugins > Adicionar). Se a tela dele ainda tiver Personalização no menu (tela antiga), use Personalização > Skills > Adicionar skill > Fazer upload e Personalização > Conectores > Adicionar conector > personalizado; em espanhol a Personalização é "Personalizar" e Skills é "Habilidades"; em inglês, "Customize" e "Skills".
1. **Baixar a skill:** "Clica neste link e salva o arquivo, sem abrir: https://github.com/avatrix-io/skills/releases/latest/download/<skill>.zip". Pedido das duas skills: os dois links (`novelinha.zip` e `fabrica-de-reels.zip`).
2. **Subir a skill:** "Clica no seu nome > Configurações > Plugins > Adicionar > Fazer upload de plugin, escolhe o zip que baixou, do jeito que veio, e clica em Fazer upload." Duas skills: um zip de cada vez. Tem que aparecer a skill na lista ("Skill · Por você"). Se o upload não aparecer, a criação de arquivos está desligada: passo 4 primeiro.
3. **Ligar a Avatrix:** "Ainda em Plugins, clica em Adicionar > Adicionar conector personalizado. No nome, escreve Avatrix; na URL do servidor MCP, cola https://avatrix.io/mcp." (Se veio outro endereço da Avatrix na mensagem, mande esse no lugar.) "Clica em Continuar, entra na sua conta da Avatrix e clica em Permitir. Tem que aparecer Conectado." Sem conta: ele cria uma em https://avatrix.io e volta.
4. **Liberar a internet pra Avatrix:** "Clica no seu nome > Configurações > Recursos. Liga Criar e editar arquivos e Usar a internet ao criar arquivos. Em Sites permitidos, clica em Gerenciar e adiciona *.avatrix.io." Tela antiga, com Permitir acesso de rede externo: ligar, escolher Só gerenciadores de pacotes e colar *.avatrix.io nos domínios permitidos. Sem Sites permitidos nem o campo dos domínios, a conta do Claude dele ainda não tem essa opção: diga isso e siga.
5. **Fechar:** "Agora abre uma conversa nova (a internet liberada só vale em conversa nova) e escreve: faz uma novelinha" (novelinha; em espanhol `haz una novelinha`, em inglês `make a novelinha`) ou "cria meu personagem" (fábrica de reels). Diga também que, ao gerar, o site pede "Permitir uma vez": é o certo pra imagem, voz e vídeo; pra ler a conta pode "Sempre permitir".

Nunca mande abrir terminal, rodar comando ou instalar programa no site. O passo a passo com mais detalhe está no `COMO-INSTALAR.md` de cada skill, parte "No site do Claude".

## No ChatGPT ou em outra IA (sem skills do Claude)
Você não instala skill fora do Claude, mas consegue fazer o mesmo trabalho: liga o conector da Avatrix e segue o `SKILL.md` de cada skill como instrução. Um passo por mensagem; espere ele dizer "feito" ou o que apareceu na tela. Se o nome de um botão na tela dele for outro, siga o que ele vê.
1. **Ligar a Avatrix (conector MCP):** no ChatGPT: "Clica no seu nome > Configurações > Apps e conectores (ou Conectores) > Configurações avançadas e liga o Modo de desenvolvedor. Volta, clica em Criar (ou Adicionar conector), escreve Avatrix no nome e cola https://avatrix.io/mcp no endereço do servidor MCP. Na autenticação, deixa OAuth, clica em Criar, entra na sua conta da Avatrix e clica em Permitir." Use o endereço da Avatrix que veio na mensagem, se veio outro. Se a conta dele não mostra essa opção (o modo de desenvolvedor depende do plano do ChatGPT), diga isso em uma frase e siga pro passo 2: dá pra usar as skills como roteiro e gerar no site da Avatrix.
   Em outra IA que aceita conector MCP remoto (Gemini, Cursor, Le Chat e parecidas): o mesmo endereço, no lugar de conectores ou servidores MCP dela.
2. **Ler as skills:** leia `skills/fabrica-de-reels/SKILL.md` e `skills/novelinha/SKILL.md` deste repositório (https://github.com/avatrix-io/skills). A partir daí, quando ele pedir "cria meu personagem" ou "faz uma novelinha", siga a skill passo a passo, com as ferramentas do conector. Sem conector, mande ele gerar cada passo em https://avatrix.io e te mostrar o resultado.
3. **Antes de gerar, sempre o custo e o "sim" dele:** a mesma trava das skills. Nada de gerar imagem, voz ou vídeo sem ele dizer "sim" para aquele passo.
4. **Fechar:** diga o que ficou ligado e o que ele escreve pra começar: `cria meu personagem` (fábrica de reels) ou `faz uma novelinha` (novelinha).

## No Claude Code

### Regras
- Não peça senha nem token, e não digite login por ele. O único passo que é dele é entrar na conta da Avatrix (passo 5).
- Rode comandos só pra esta instalação: o clone deste repositório, os comandos `claude plugin` e `claude mcp`, e a cópia da pasta da skill pro projeto. Nada de apagar ou mexer em outros arquivos do usuário.
- Não gere imagem nem vídeo durante a instalação. Ela não gasta crédito.
- Deu erro num passo: diga o erro em uma frase e o que ele pode fazer. Não invente um caminho por fora.

## 0. Qual skill e onde
- `novelinha`: série curta com personagens de IA, em partes.
- `fabrica-de-reels`: personagem 100% IA e reels clonados de virais.
- `modelar-ads`: recria um anúncio que já vende com outra pessoa. Pra ela, não siga os passos abaixo: leia e siga a parte "Para o Claude" de `skills/modelar-ads/COMO-INSTALAR.md`.
- Pasta de trabalho: a pasta aberta agora. Se ela tiver outra skill da Avatrix instalada (pasta `.claude/skills/novelinha` ou `.claude/skills/fabrica-de-reels`, ou o plugin na lista do passo 2), não ponha a segunda na mesma pasta: cada uma tem a própria trava do "sim" e as duas juntas se atrapalham. Crie uma subpasta (`minhas-novelas` ou `meus-reels`) e instale lá. Pedido das duas: uma em cada subpasta.

## 1. Baixar o repositório
```bash
git clone --depth 1 https://github.com/avatrix-io/skills "${TMPDIR:-/tmp}/avatrix-skills" 2>/dev/null || git -C "${TMPDIR:-/tmp}/avatrix-skills" pull --ff-only
```
Sem `git`: diga que precisa dele (git-scm.com) e pare.

## 2. Instalar a skill
Tem o comando `claude plugin` (`claude plugin --help` responde)? Use o plugin, que já traz a trava do "sim" e o aviso de versão nova. Rode dentro da pasta de trabalho:
```bash
claude plugin marketplace add avatrix-io/skills    # se já existir, rode: claude plugin marketplace update avatrix-skills
claude plugin install <skill>@avatrix-skills --scope project
```
Na fábrica de reels, junte também ao `.claude/settings.json` da pasta de trabalho (crie se não existir; sem apagar o que já está lá) o bloco `permissions` do passo "A trava do sim" do `COMO-INSTALAR.md` dela (em `${TMPDIR:-/tmp}/avatrix-skills/skills/fabrica-de-reels/COMO-INSTALAR.md`): o plugin não traz a confirmação na tela antes de repostar, mandar DM à mão e responder comentário.

Sem `claude plugin`: copie a skill pro projeto e ligue a trava à mão.
```bash
mkdir -p .claude/skills && cp -R "${TMPDIR:-/tmp}/avatrix-skills/skills/<skill>" .claude/skills/
```
Depois a trava: siga o passo "A trava do sim" do `COMO-INSTALAR.md` da skill (`.claude/skills/<skill>/COMO-INSTALAR.md`). Se `.claude/settings.json` já existir, junte os blocos `hooks` e `permissions` (este, na fábrica de reels) ao que já está lá, sem apagar nada. Na cópia não há aviso de versão nova: pra atualizar, rode este passo de novo.

## 3. Conferir que carregou
- Plugin: `claude plugin list` mostra `<skill>@avatrix-skills` com status ligado.
- Cópia: `.claude/skills/<skill>/SKILL.md` existe.
A skill aparece numa sessão nova do Claude Code (ou depois de `/reload-plugins`).

## 4. Ligar a Avatrix
`claude mcp list` já mostra `avatrix`? Pule. Senão (o endereço entre aspas: no zsh do Mac, um `?` solto quebra o comando):
```bash
claude mcp add --transport http avatrix "https://avatrix.io/mcp"
```
Veio outro endereço da Avatrix na mensagem (veja "Endereço do conector" no topo)? Troque pelo que veio, mantendo as aspas.

## 5. Login (só o usuário faz)
Pare aqui e diga a ele, com estas palavras (ou as mesmas no idioma dele): "Agora é com você: digite /mcp, escolha avatrix e entre na sua conta da Avatrix no navegador que abrir. Eu não vejo nem digito a sua senha."

## 6. ffmpeg
`ffmpeg -version` responde? Pule. Senão, diga o comando e pergunte se pode rodar: Mac `brew install ffmpeg`; Windows `winget install ffmpeg`; Linux `sudo apt install ffmpeg`. Só rode com o ok dele.

Na fábrica de reels, confira também `python3 --version` (os scripts dela pedem o Python 3). Não responde: Mac `xcode-select --install`; Windows `winget install Python.Python.3.12`; Linux `sudo apt install python3`; só com o ok dele. No Windows, a trava roda no Git Bash (vem com o Git).

## 7. Fechar
Apague a cópia temporária (`rm -rf "${TMPDIR:-/tmp}/avatrix-skills"`) e diga ao usuário, numa mensagem curta:
- o que ficou instalado e em qual pasta;
- que precisa abrir uma sessão nova do Claude Code nessa pasta (e fazer o login do passo 5, se ainda não fez);
- o que digitar pra começar: `faz uma novelinha` (novelinha; em espanhol `haz una novelinha`, em inglês `make a novelinha`) ou `cria meu personagem` (fábrica de reels).
