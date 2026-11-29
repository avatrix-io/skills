# Como instalar a skill fábrica de reels (presente)

Esta skill faz um reel por dia com um personagem de IA, a partir de um vídeo que já viralizou, tudo na sua conta da **Avatrix**. Ela usa só as ferramentas do presente: **GPT Image** (o rosto e as imagens das cenas), **Persona Pro** e **Avatar Pro** (o personagem falando). Antes de cada geração ela mostra o preço e só gasta crédito depois do seu "sim".

A instalação não pede e-mail, cadastro nem senha. Você só precisa do Claude (o site [claude.ai](https://claude.ai), o aplicativo ou o Claude Code) e de uma conta na Avatrix.

## O jeito mais fácil: cole esta mensagem no Claude

Abra o Claude (no Claude Code, na pasta onde você quer trabalhar) e cole:

```text
Instala pra mim a skill fabrica-de-reels-presente da Avatrix. O passo a passo está em https://raw.githubusercontent.com/avatrix-io/skills/main/skills/fabrica-de-reels-presente/COMO-INSTALAR.md: lê e segue a parte "Para o Claude". No Claude Code, faz tudo sozinho. No site ou no app do Claude, me guia nos cliques, um por vez. No fim, me diz o que eu digito pra começar.
```

## No site ou no app do Claude, só clicando

1. **Baixe a skill:** [fabrica-de-reels-presente.zip](https://github.com/avatrix-io/skills/releases/latest/download/fabrica-de-reels-presente.zip). Salve o arquivo do jeito que veio, sem abrir.
2. **Suba a skill:** no Claude, clique no seu nome > Configurações > Plugins > Adicionar > Fazer upload de plugin, escolha o zip e clique em Fazer upload. Na tela antiga, com Personalização no menu: Personalização > Skills > Adicionar skill > Fazer upload.
3. **Ligue a Avatrix:** ainda em Plugins, clique em Adicionar > Adicionar conector personalizado. Nome: `Avatrix`. URL do servidor MCP: `https://avatrix.io/mcp`. Clique em Continuar, entre na sua conta da Avatrix e clique em Permitir. Tem que aparecer "Conectado". Na tela antiga: Personalização > Conectores > Adicionar conector > personalizado, com o mesmo nome e endereço.
4. **Libere a Avatrix pra montar o reel:** clique no seu nome > Configurações > Recursos. Ligue "Criar e editar arquivos" e "Usar a internet ao criar arquivos". Em "Sites permitidos", clique em Gerenciar e adicione `*.avatrix.io`. Se essa opção não aparecer, a sua conta do Claude ainda não tem ela: siga assim mesmo.
5. **Comece:** abra uma conversa nova (a internet liberada só vale em conversa nova) e escreva "cria meu personagem". Quando o site pedir licença pra gerar imagem, voz ou vídeo, clique em **Permitir uma vez**; pra ler a sua conta, pode clicar em Sempre permitir.

## No Claude Code, no terminal

Na pasta do projeto (por exemplo, `meus-reels`):

```bash
git clone --depth 1 https://github.com/avatrix-io/skills "${TMPDIR:-/tmp}/avatrix-skills"
mkdir -p .claude/skills && cp -R "${TMPDIR:-/tmp}/avatrix-skills/skills/fabrica-de-reels-presente" .claude/skills/
rm -rf "${TMPDIR:-/tmp}/avatrix-skills"
claude mcp add --transport http avatrix "https://avatrix.io/mcp"
```

Depois abra o Claude Code nessa pasta, digite `/mcp`, escolha `avatrix` e entre na sua conta da Avatrix. Pra montar o reel no computador, instale o ffmpeg: Mac `brew install ffmpeg`, Windows `winget install ffmpeg`, Linux `sudo apt install ffmpeg`. Para começar, escreva "cria meu personagem".

## Quanto custa

Valores de referência de 29/11/2026; a skill mostra o preço certo antes de cada gasto.
- **O personagem** (uma vez): cerca de 40 créditos.
- **Um reel de uns 30 segundos:** cerca de 70 a 80 créditos.
- **Com 300 créditos:** o personagem e de 2 a 3 reels de uns 30 segundos.

## Para o Claude

Você está instalando a skill `fabrica-de-reels-presente` da Avatrix. Fale com a pessoa em português simples.

- **Não peça e-mail, senha nem token**, e não digite login por ela. O único passo dela é entrar na conta da Avatrix.
- **No site ou no app do Claude** (sem terminal): mande um passo por mensagem, na ordem da parte "No site ou no app do Claude" acima, e espere ela dizer "feito" antes do próximo. Se um botão tiver outro nome na tela dela, siga o que ela vê. Nunca mande abrir terminal nem instalar programa.
- **No Claude Code:** diga antes o que cada comando faz e rode os comandos da parte "No Claude Code" acima, na pasta aberta. Não mexa em outros arquivos. Se `claude mcp list` já mostrar `avatrix`, pule o `claude mcp add`. Se `ffmpeg -version` não responder, diga o comando de instalar e só rode com o ok dela. Depois, pare e diga: "Agora é com você: digite /mcp, escolha avatrix e entre na sua conta da Avatrix. Eu não vejo nem digito a sua senha."
- Se a pasta já tiver a skill oficial `fabrica-de-reels` (em `.claude/skills/fabrica-de-reels`), instale esta numa subpasta nova (por exemplo, `meus-reels-presente`), pra as duas não se atrapalharem.
- A instalação não gera nada e não gasta crédito.
- No fim, diga numa mensagem curta o que ficou instalado e que, numa conversa nova (ou sessão nova do Claude Code), é só escrever "cria meu personagem".
