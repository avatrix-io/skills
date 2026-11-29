# Como instalar a skill novelinha (presente)

Esta skill é o passo a passo pra fazer uma novelinha com IA na sua conta da **Avatrix**, em partes, com os mesmos personagens do começo ao fim. Ela usa só as ferramentas do presente: **GPT Image 2.5 em 1K** (as fotos), **Avatar Pro** e **Persona Pro** (as cenas com fala).

A instalação não pede e-mail, cadastro nem senha. Você só precisa do Claude (o site [claude.ai](https://claude.ai), o aplicativo ou o Claude Code) e de uma conta na Avatrix.

## O jeito mais fácil: cole esta mensagem no Claude

Abra o Claude (no Claude Code, na pasta onde você quer trabalhar) e cole:

```text
Instala pra mim a skill novelinha-presente da Avatrix. O passo a passo está em https://raw.githubusercontent.com/avatrix-io/skills/main/skills/novelinha-presente/COMO-INSTALAR.md: lê e segue a parte "Para o Claude". No Claude Code, faz tudo sozinho. No site ou no app do Claude, me guia nos cliques, um por vez. No fim, me diz o que eu digito pra começar.
```

## No site ou no app do Claude, só clicando

1. **Baixe a skill:** [novelinha-presente.zip](https://github.com/avatrix-io/skills/releases/latest/download/novelinha-presente.zip). Salve o arquivo do jeito que veio, sem abrir.
2. **Suba a skill:** no Claude, clique no seu nome > Configurações > Plugins > Adicionar > Fazer upload de plugin, escolha o zip e clique em Fazer upload. Na tela antiga, com Personalização no menu: Personalização > Skills > Adicionar skill > Fazer upload.
3. **Ligue a Avatrix (opcional, mas ajuda):** ainda em Plugins, clique em Adicionar > Adicionar conector personalizado. Nome: `Avatrix`. URL do servidor MCP: `https://avatrix.io/mcp`. Clique em Continuar, entre na sua conta da Avatrix e clique em Permitir. Com ela ligada, o Claude pode gerar as fotos e as cenas por você, sempre mostrando o preço antes. Sem ela, você gera no site da Avatrix e o Claude te guia.
4. **Comece:** abra uma conversa nova e escreva "quero fazer uma novelinha".

## No Claude Code, no terminal

Na pasta do projeto (por exemplo, `minhas-novelas`):

```bash
git clone --depth 1 https://github.com/avatrix-io/skills "${TMPDIR:-/tmp}/avatrix-skills"
mkdir -p .claude/skills && cp -R "${TMPDIR:-/tmp}/avatrix-skills/skills/novelinha-presente" .claude/skills/
rm -rf "${TMPDIR:-/tmp}/avatrix-skills"
claude mcp add --transport http avatrix "https://avatrix.io/mcp"
```

Depois abra o Claude Code nessa pasta, digite `/mcp`, escolha `avatrix` e entre na sua conta da Avatrix. Para começar, escreva "quero fazer uma novelinha".

## Quanto custa

Uma Parte 1 de 1 minuto, com 3 personagens e 6 cenas, fica em torno de **150 créditos**; as partes seguintes, em torno de 140 (valores de referência de 29/11/2026). Antes de cada geração, a tela mostra o custo: vale o número que ela mostra. Toda foto sai no **GPT Image 2.5 em 1K**, a cerca de 4 créditos; sem escolher o modelo e a qualidade, a foto custa cerca de 18.

## Para o Claude

Você está instalando a skill `novelinha-presente` da Avatrix. Fale com a pessoa em português simples.

- **Não peça e-mail, senha nem token**, e não digite login por ela. O único passo dela é entrar na conta da Avatrix.
- **No site ou no app do Claude** (sem terminal): mande um passo por mensagem, na ordem da parte "No site ou no app do Claude" acima, e espere ela dizer "feito" antes do próximo. Se um botão tiver outro nome na tela dela, siga o que ela vê. Nunca mande abrir terminal nem instalar programa.
- **No Claude Code:** diga antes o que cada comando faz e rode os comandos da parte "No Claude Code" acima, na pasta aberta. Não mexa em outros arquivos. Se `claude mcp list` já mostrar `avatrix`, pule o `claude mcp add`. Depois, pare e diga: "Agora é com você: digite /mcp, escolha avatrix e entre na sua conta da Avatrix. Eu não vejo nem digito a sua senha."
- Se a pasta já tiver a skill oficial `novelinha` (em `.claude/skills/novelinha`), instale esta numa subpasta nova (por exemplo, `minhas-novelas-presente`), pra as duas não se atrapalharem.
- A instalação não gera nada e não gasta crédito.
- No fim, diga numa mensagem curta o que ficou instalado e que, numa conversa nova (ou sessão nova do Claude Code), é só escrever "quero fazer uma novelinha".
