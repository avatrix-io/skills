---
name: fabrica-de-reels-presente
description: "Fábrica de reels de um personagem de IA que posta todo dia, feita na Avatrix só com Persona Pro, Avatar Pro e GPT Image. Cria o personagem uma vez, acha o viral do dia, copia o mecanismo dele batida por batida, gera as cenas com o preço antes e o \"sim\" da pessoa, monta o reel, escreve a legenda com \"Comenta PALAVRA\", o primeiro comentário e o direct, e marca o ritmo de postagem. Use quando a pessoa disser \"cria meu personagem\", \"faz o reel de hoje\", \"clona esse viral pro meu personagem\", \"quanto custa um reel\", \"escreve a legenda e o direct\", \"qual o ritmo de postagem\", \"como foi o reel de ontem\". NÃO use pra novelinha em partes, anúncio, carrossel ou foto solta."
---

# Fábrica de reels: um personagem postando todo dia

Esta skill faz um reel por dia com um personagem que não existe, a partir de um vídeo que já viralizou. A geração é toda na Avatrix, com 3 ferramentas: **GPT Image** (o rosto e as imagens das cenas), **Persona Pro** e **Avatar Pro** (o personagem falando). O resto (achar o viral, o roteiro, a legenda, o direct, a montagem e o ritmo) é com você, o Claude.

Na primeira mensagem, diga numa linha: "Eu te mostro o preço antes de cada geração e só gasto crédito quando você responder sim."

## Regras (valem em todos os passos)

1. **Preço antes, gasto só com "sim".** Toda chamada que gasta crédito vai antes com `get_cost: true`. Mostre o total numa linha e espere "sim". Pergunta que não é de dinheiro pede "ok". Passou do total aprovado: pare e pergunte.
2. **Só as 3 ferramentas.** Imagem no GPT Image; vídeo no Persona Pro ou no Avatar Pro. Outros modelos de vídeo custam muito mais por segundo: não use sem a pessoa pedir pelo nome, e cote antes.
3. **Todo reel parte de um viral real.** Nunca invente o assunto do zero.
4. **O mecanismo do viral fica.** Gancho, promessa, objeto do 1º quadro, ordem das batidas, exagero e virada ficam fortes como vieram. Muda só o que é da pessoa do viral (rosto, nome, marca, produto, link).
5. **O personagem tem rosto novo.** Nunca o rosto, o nome ou a voz de uma pessoa real ou famosa. Foto de gente de verdade só se for da própria pessoa que usa a skill.
6. **Nada inventado.** Sem número, depoimento, resultado ou prazo que a pessoa não deu. Nunca prometa visualização nem dinheiro.
7. **Nunca gere de novo "pra tentar de novo".** "Ainda gerando" se espera com `wait_for_task`. Grave o id de cada geração na hora em que mandar. Só refaça depois de ver que falhou, e isso entra no total aprovado.
8. **Português simples**, frase curta. Diga "a palavra pra comentar", não "CTA".

## Antes de começar (0 crédito)

- **A Avatrix ligada no Claude.** Teste com `get_credits` e `list_influencers`. Sem resposta, no site do Claude: "Clica no seu nome > Configurações > Plugins > Adicionar > Adicionar conector personalizado. No nome, escreve Avatrix; na URL, cola https://avatrix.io/mcp, clica em Continuar, entra na sua conta da Avatrix e clica em Permitir. Depois abre uma conversa nova." No Claude Code: `claude mcp add --transport http avatrix "https://avatrix.io/mcp"` e `/mcp` pra entrar.
- **O saldo.** Leia `get_credits` e diga quantos reels de ~30 s ele paga (a conta está em "Quanto custa um reel"). Faltando: diga quanto falta e mostre `show_plans`. Nunca compre crédito pela pessoa.
- **Pasta de trabalho:** `fabrica/<personagem>/`, com um `estado.json` (o personagem, a voz, a grade, as palavras já usadas, os reels e os posts) e uma pasta por reel, `fabrica/<personagem>/reels/<AAAA-MM-DD>-<tema>/`. No site do Claude, ao fim de cada passo, mostre um bloco curto pra copiar com o que já foi feito (ids do personagem, das imagens e das cenas, o roteiro, a palavra, a legenda): "Se a conversa travar, abre uma nova, cola isso e escreve: continua o reel."

## Passo 1. O personagem (uma vez só, ~40 créditos)

1. **A ficha, numa rodada só de perguntas** (com 3 sugestões pra cada item que faltar; nada inventado sem a pessoa escolher):
   - o ofício ou o papel (quem ele é pro público);
   - 3 marcas que se veem na tela (roupa, objeto, cabelo, lugar);
   - o jeito de falar (frase curta ou longa, expressões, como chama quem assiste);
   - o lugar onde ele grava e o objeto que sempre aparece;
   - um porquê (o que ele defende) e um inimigo (o que ele combate);
   - o que ele entrega pra quem comentar (a lista, o passo a passo, a página da pessoa).
   Copie o **tipo** de personagem que viraliza no nicho, nunca a cara ou o nome de alguém.
2. **3 rostos diferentes, a pessoa escolhe:** `generate_influencer` com `get_cost: true` antes ("3 rostos, ~30 créditos. Posso gerar? Responde sim."). Salve o escolhido com `create_influencer` (não cobra). Tem foto própria pra ser o rosto: suba e salve, sem gerar.
3. **Fotos fixas só quando a cena pedir** (o corpo inteiro com a roupa, a foto com o objeto): `generate_image` com `model: gpt-image-2.5-sunburst`, `quality: 1K`, `aspectRatio: 9:16` e o rosto salvo em `referenceImages`. ~4 créditos cada. **Sempre mande o modelo e a qualidade:** sem eles a Avatrix usa o padrão, de ~18 créditos por imagem.
4. **A voz.** O Persona Pro fala com o áudio que recebe; o Avatar Pro também pode inventar a voz a partir da fala escrita. Dois caminhos (diga à pessoa qual e por quê):
   - **Com voz fixa (recomendado):** a voz é escolhida uma vez, ouvindo 3 amostras, e salva na ficha do personagem. Toda fala sai de `generate_voice` com o `influencerId` do personagem e **sem** `voiceId` (assim é sempre a voz da ficha). A fala custa pouco (~2 a 3 créditos por frase), mas não é uma das 3 ferramentas: sai do saldo comum da conta.
   - **Só com as 3 ferramentas:** o Avatar Pro com a fala escrita no pedido e a voz descrita sempre com as mesmas palavras. Custa só o vídeo, mas a voz pode variar um pouco de uma cena pra outra: avise isso antes.

## Passo 2. Achar o viral (0 crédito)

- **Onde:** perfis do mesmo tipo do personagem, a busca da rede pelo assunto do nicho e os Shorts públicos do YouTube. A pessoa abre no celular dela e cola os links; você nunca entra na conta de ninguém, nunca pede senha.
- **Recente:** postado nos últimos 2 dias (no máximo 7). Viral velho já passou da onda.
- **Os 3 sinais:** (1) muita visualização em pouco tempo, bem acima dos outros posts do mesmo perfil; (2) o 1º quadro mostra um objeto ou uma ação que se entende sem som; (3) muito comentário, salvamento ou compartilhamento.
- **A régua:** visualizações do post ÷ a mediana do próprio criador (dos últimos posts dele). 3 vezes ou mais é sinal forte; abaixo de 1,5 é o dia normal dele. Um post de 400 mil num perfil que faz 30 mil vale mais que um de 2 milhões num perfil que faz 2 milhões.
- **Tema repetido não:** o assunto não saiu no perfil nos últimos 14 dias.
- Peça 2 ou 3 links e ajude a escolher 1: o de gancho mais fácil de entender nos 3 primeiros segundos.

## Passo 3. Desmontar o viral (0 crédito, ou ~2 pra baixar)

- **A fala inteira, palavra por palavra, com o tempo de cada frase**, e cada troca de cena. Baixar pela Avatrix (`download_social`) custa ~2 créditos do saldo comum, com cotação antes. Sem baixar: a pessoa cola a legenda e a fala do vídeo.
- **A tabela das batidas:** uma linha por frase do viral, com o tempo, a frase e o que ela faz (abre, promete, prova, vira, explica um passo, manda comentar).
- **O teste de tirar.** Pra cada coisa do viral (o objeto do 1º quadro, a pergunta da abertura, a ordem dos passos, a virada, o exagero, o inimigo, o enfeite na tela), pergunte: "tiro isso e o vídeo ainda prende?". Ainda prende: é **casca**, pode trocar. Para de prender: é **mecanismo**, vai pro roteiro no mesmo lugar e no mesmo tempo. Escreva as duas listas. O valor do outro (a receita exata dele, o produto dele) e o anúncio do criador do viral (o curso, o link, o "me segue" dele) são casca: saem.

## Passo 4. O roteiro sem matar o mecanismo (0 crédito)

- **Mesma arquitetura:** batida por batida da tabela, com o personagem, o lugar e o valor dele. Tirar uma batida é decisão escrita no roteiro, com o motivo; nunca esquecimento.
- **Mesmo tamanho:** o mesmo número de palavras do viral, com até 15% a mais ou a menos. Menos é clone raso; mais é reel corrido.
- **A abertura mostra o que a pessoa ganha ou o problema, não o como.** O ingrediente, o passo ou o nome do método ficam pro meio. Quem recebe o método na 1ª frase já levou e passa o dedo.
- **Cada cena: 1 a 3 frases inteiras, de 5 a 8 s, e uma imagem própria.** Nunca 2 cenas com a mesma imagem. Máximo de 15 s de fala por cena; o vídeo cobra no mínimo 5 s, então cena com menos de ~3 s de fala se junta com a vizinha.
- **O 1º quadro copia a composição do quadro 0 do viral** (o que está na frente, onde e de que distância), com o personagem e o objeto dele.
- **A fala não desmente a imagem.** Toda pergunta feita na fala tem resposta na fala seguinte. Número e fato só se o viral tem e você conferiu.
- **No texto que vai pra voz, número por extenso** ("três colheres"), sem símbolo (%, R$, /) e sem palavra toda em maiúscula.
- **O gancho escrito:** até 18 letras por linha, no máximo 2 linhas, nos 3 primeiros segundos, com a mesma palavra que o personagem fala.
- **O fecho:** "Comenta PALAVRA que eu te mando <a coisa>", na voz do personagem (veja o Passo 7).
- Antes de mostrar, leia só as falas em ordem, como quem nunca viu o viral, e conserte buraco, pergunta sem resposta e frase que o personagem não diria. Mostre a tabela (cena, tempo do viral, fala, o que aparece) e pergunte: "Sigo com esse roteiro? Responde ok."

## Passo 5. Gerar (o "sim" do reel)

1. **Cote tudo antes, numa linha:** "<N> cenas · ~<N> s · imagens ~<N> · vídeo ~<N> (· falas ~<N> do saldo comum) = ~<N> créditos · com folga pra refazer 1 cena: <N>. Posso gastar até <N> nesse reel? Responde sim." O vídeo do Persona Pro só cota com o áudio pronto: até lá, use a conta de "Quanto custa um reel" e diga que é estimativa.
2. **Ordem: fala → imagem → vídeo.** A fala fecha o tempo de cada cena antes do gasto grande.
   - Falas (caminho com voz fixa): um lote de `generate_voice`, uma frase por pedido, com o `influencerId` e sem `voiceId`. Junte as frases de cada cena com `join_audio` (não cobra), uns 0,4 s entre uma e outra. Ouça: frase pulada, palavra trocada ou silêncio longo no meio se refaz agora, porque a fala é barata e o vídeo em cima dela não é.
   - Imagens: um lote de `generate_image`, uma por cena, `model: gpt-image-2.5-sunburst`, `quality: 1K`, 9:16, com o rosto salvo (e a foto fixa que a cena pede) em `referenceImages`. A imagem mostra a coisa na palavra em que ela é dita.
   - Vídeo: **primeiro a cena com mais palavras, sozinha.** Mostre e espere o "gostei" antes de mandar as outras num lote (`generate_batch`, até 12 pedidos, com a cotação do lote antes). Cada cena leva de 3 a 5 minutos.
3. **Persona Pro (com a fala pronta):** `generate_video` com `model: avatrix-persona-pro`, `mode: audio_to_video`, `referenceImages`: a imagem da cena, `audioUrl`: a fala juntada da cena, `aspectRatio: 9:16`, `resolution: 1080p`. O pedido, em inglês, com a fala em português dentro de `<d>`, palavra por palavra a do áudio (sem ela a ferramenta recusa antes de cobrar):
   ```
   subject_definitions:
   <Subject 1> is the person in <Picture 1> (<Nome>): <idade>, <3 traços que se veem>, <roupa>.
   <Subject 2> is the <lugar> in <Picture 1>: <3 ou 4 objetos do lugar>.
   <Audio 1> is the complete Brazilian Portuguese speech track: <Subject 1> (S1) speaks it.

   summary:
   [reference generation + audio reuse] One handheld selfie shot of <Subject 1> in <Subject 2>, speaking the line carried by <Audio 1>.

   retention_analysis:
   <Subject 1>: fully_preserved - facial identity and clothes stay exactly the same.
   <Subject 2>: fully_preserved - the place and the light stay the same, with no invented elements.
   <Audio 1>: fully_copy - reused 1:1 as the complete final audio track.

   detailed_description:
   Raw, realistic phone-camera look, natural daylight, real skin texture. Slight natural sway, no cuts. Only <Subject 1> speaks. No subtitles or on-screen text.
   [Shot 1] Medium close-up, eyes to the lens. <2 ou 3 gestos presos a palavras da fala: "on '<palavra>' she raises one hand">. <Subject 1> (S1) says with natural synchronized mouth movement, in the exact voice and timing of <Audio 1>, <d>[Portuguese] <a fala da cena></d> The character says this line only once, then stays silent with the mouth closed. Hands are well formed with five fingers each.

   overall_soundscape:
   The complete soundtrack is <Audio 1> reused 1:1, with no added music or sound effects.
   ```
   Emoção vai como o que o corpo faz ("eyebrows raised, half smile"), nunca adjetivo. Não escreva o que não quer na cena: negação desenha a coisa.
4. **Avatar Pro.** Com a fala pronta: o mesmo áudio, `model: avatrix-avatar-pro`, `mode: audio_to_video`, `resolution: 720p` (a voz sai igual). Sem fala (caminho só com as 3 ferramentas): `mode: ref_images`, a imagem da cena em `referenceImages` e a fala escrita no pedido, com a voz descrita sempre igual:
   ```
   <Subject1><Nome>是<Picture 1>中<quem é: idade, traços, roupa>，保留参考图中的面部特征、身材比例以及整体外貌。
   <Subject1>，S1 始终使用一种固定的声音：<a voz: altura, textura, ritmo>；从头到尾同一个音调。只说葡萄牙语。

   场景、构图、道具位置和光线与<Picture 1>完全一致：<o lugar>。固定机位，镜头完全不动，不切镜头，背景不变。

   [Shot 1]
   <o enquadramento e a ação da cena, com o objeto>，边做边说：
   <Subject 1> (S1) says:
   <d>[Português do Brasil]<a fala da cena></d>

   【禁止项】
   字幕/UI/水印/Logo/角标

   【强制声明】
   无背景音乐，仅保留环境音与人声；台词只说一遍，不重复任何词，说完闭嘴继续动作；双手正常，每只手五根手指。
   ```
5. **Quando a Avatrix recusa:** recusa pelo pedido (falta a fala em `<d>`, áudio acima de 15 s, foto ruim): conserte e mande de novo. O Persona Pro falhou 2 vezes sem dizer o motivo: pergunte se espera ou se segue no Avatar Pro com o mesmo áudio (cote de novo). A voz do personagem sumiu da conta: pare e diga; nunca outra voz no lugar.

## Passo 6. Montar e conferir (0 crédito)

- Junte as cenas na ordem: no Claude Code ou no site do Claude, `ffmpeg` (`ffmpeg -f concat -safe 0 -i lista.txt -c copy reel.mp4`, com `lista.txt` listando `file 'cena01.mp4'` linha por linha); ou no Editor da Avatrix.
- Ponha na edição (nunca no pedido do vídeo): o gancho escrito nos 3 primeiros segundos e "Comenta PALAVRA" no fim. Texto dentro da área segura do Reels (em 1080x1920, de y 240 a 1470; o lado direito abaixo da metade fica livre pros botões). Legenda falada em pedaços de 1 a 3 palavras no terço de baixo, nunca em cima do rosto.
- **Confira antes de mostrar:** o rosto é o mesmo em toda cena; a boca bate com a fala; nenhuma palavra trocada ou pulada; nenhuma imagem parada demais; o reel ficou entre 85% e 115% do tempo do viral. Cena que mata o entendimento se refaz (dentro da folga); detalhe que não muda nada fica.

## Quanto custa um reel

Preço por segundo cobrado por cena, arredondado pra cima, com mínimo de 5 s por cena (tarifa de 29/11/2026; **a cotação da ferramenta é que vale**, sempre mostre ela):

| Ferramenta | Preço | Exemplos |
|---|---|---|
| Persona Pro (1080p) | 1,63 crédito por segundo | cena de 5 s = 9 · 6 s = 10 · 8 s = 14 · 10 s = 17 |
| Avatar Pro (720p) | 1,89 crédito por segundo | cena de 5 s = 10 · 6 s = 12 · 8 s = 16 · 10 s = 19 |
| GPT Image 2.5 Sunburst, 1K | ~4 créditos por imagem | 5 cenas = ~20 (sem escolher o modelo: ~18 cada) |
| Fala da voz fixa (fora das 3) | ~2 a 3 créditos por frase | 8 frases = ~20 |

| Reel | Persona Pro + voz fixa | Só Avatar Pro (só as 3 ferramentas) |
|---|---|---|
| ~30 s (5 cenas de 6 s) | ~70 (imagens 20 + vídeo 50) + ~20 de fala | ~80 (imagens 20 + vídeo 60) |
| ~45 s (7 cenas) | ~105 + ~30 de fala | ~120 |
| ~60 s (10 cenas) | ~140 + ~40 de fala | ~160 |

- Some a folga pra refazer 1 cena (~15) no total que pede o "sim".
- Personagem novo, uma vez: ~40 (3 rostos ~30 + 2 fotos fixas ~8).
- **Com 300 créditos:** o personagem e de 2 a 3 reels de ~30 s.
- **Pra postar todo dia:** 1 reel de ~30 s por dia são ~2.400 créditos por mês. Mostre `show_plans` e diga quantos reels por mês cada plano paga, sem escolher pela pessoa.

## Passo 7. A legenda, o primeiro comentário e o direct (0 crédito)

- **A palavra pra comentar:** uma palavra só, que o perfil ainda não usou, do assunto do vídeo (até 18 letras com o "Comenta"). É a mesma na fala (em minúscula, como se fala), escrita no fim do vídeo, na 1ª linha da legenda e no gatilho do direct (em maiúscula na tela e na legenda: "Comenta PLANTA").
- **Legenda:** 1ª linha = "Comenta PALAVRA que eu te mando <a coisa>." (ela aparece antes do "... mais"). Depois, 2 a 4 linhas curtas na voz do personagem, com as palavras que o público busca. De 3 a 5 hashtags específicas do assunto; nunca #viral, #fyp, #explorar. Sem link na legenda do Instagram.
- **Primeiro comentário:** no Instagram, "Comenta PALAVRA aqui embaixo que eu te mando no direct"; no Facebook, a mesma chamada **com o link** (no Facebook, o link no comentário funciona). Fixe esse comentário à mão no app.
- **O direct, curto e feito pro clique:** saudação + UMA frase (o que é e pra que serve) + "👇 Toca no botão aqui embaixo". Até ~280 caracteres, 1 a 3 emojis. **Não repita o conteúdo do vídeo** no direct. O link vai só no botão, nunca solto no texto. O botão diz o que a pessoa ganha, até 20 caracteres ("📖 Ver a lista", "▶️ Ver o passo a passo"), nunca "Quero comprar".
  > Exemplo (personagem inventada): "Oi, minha flor! 💅 É o truque do óleo morno que segura o esmalte a semana inteira. 👇 Toca no botão aqui embaixo" · botão "💅 Ver o truque".
- **As palavras que disparam o direct:** a palavra, ela sem acento, no plural e 1 ou 2 erros comuns de digitação (PLANTA: planta, plantas, plnta). **Nunca** letra solta, vogal, emoji, "sim" ou "ok": isso dispara em quase todo comentário e o direct vira spam.
- **Como o direct sai:**
  - **Piloto Automático da Avatrix:** liga o direct pela palavra num post já publicado e mede o post no dia seguinte. Precisa de um lugar do Piloto na conta (o plano Ultimate inclui 1; nos outros, compra-se à parte: confira o preço na tela antes). Sem lugar, as ferramentas do Piloto respondem que a conta ainda não tem o Piloto: não é falha, siga pelos outros caminhos.
  - **Outro robô de direct que a pessoa já usa:** cole a mesma palavra, o mesmo texto e o mesmo botão.
  - **À mão** nos primeiros reels: responder cada comentário com a palavra e mandar o direct.
- **Confira o direct que sai de verdade:** comente a palavra de outra conta e veja o que chega (texto e botão). Se o robô mostrar mensagens recusadas ou seguradas pela Meta, o direct parou: avise a pessoa e não ligue mais automações em cima; a legenda e o comentário fixado seguem levando ao link.

## Passo 8. O ritmo de postagem

- **Comece com 1 reel por dia, sempre no mesmo horário.** Sugira 3 horários (07:00, 12:00 ou 19:00, no fuso da pessoa) e deixe ela escolher. Nunca 2 posts do mesmo perfil no mesmo horário.
- **O mesmo reel no Instagram e no Facebook**, cada um com o seu primeiro comentário.
- **Faça o de amanhã hoje:** viral escolhido, roteiro aprovado e reel montado um dia antes. Cada cena leva minutos pra gerar, e viral bom some em 2 dias.
- **Semana 1: 7 virais diferentes**, com ganchos de tipos diferentes, pra descobrir o que puxa nesse personagem.
- **Só suba pra 2 ou 3 por dia com viral bom** (os 3 sinais do Passo 2) e saldo que cubra. Quantidade com viral fraco não ajuda.
- **Primeiras horas de um reel que dispara** (passou de 10 mil visualizações ou de 5 vezes o normal do perfil): confira na hora se o direct está saindo, se o comentário com a palavra está fixado e, no Facebook, se o comentário com o link está lá. É nessa hora que os comentários chegam.

## Passo 9. Medir e repetir o que funcionou (0 crédito)

- **24 horas depois do post**, nunca antes: visualizações, comentários e directs enviados (pelo Piloto ou pelo robô; à mão, a pessoa lê no app e cola).
- Compare com a **mediana dos últimos 10 reels** do perfil. Com menos de 5 medidos, diga que ainda é cedo pra concluir; número baixo no começo não é fracasso.
- Anote qual tipo de gancho e de viral puxou mais e prefira esse tipo na escolha do próximo viral.
- **Reel com 2 vezes a mediana:** ofereça 2 versões dele (o mesmo mecanismo e a mesma palavra, com outro objeto ou outro exemplo), postadas com pelo menos 2 dias de distância do original e entre si.

## Quando parar e chamar a pessoa

- O "sim" de cada gasto, e qualquer passo que passe do total aprovado.
- O ok da legenda e do horário nos 3 primeiros posts do perfil.
- Saldo menor que o total do reel.
- A mesma cena falhou 2 vezes: mostre as duas tentativas.
- O viral tem uma 2ª pessoa no quadro: quem faz ela (outro personagem salvo) ou se a cena fica só com o personagem.
- O tema já saiu no perfil nos últimos 14 dias.

## Limites (diga com honestidade)

- Nada aqui garante visualização nem venda. A skill copia o que está funcionando agora, de forma medida, e acerta o gancho antes de gastar.
- Formato envelhece: os virais de referência se refazem toda semana.
- Esta skill não entra em conta de rede social, não segue ninguém e não posta sozinha sem o Piloto Automático ou outro robô ligado pela pessoa.
