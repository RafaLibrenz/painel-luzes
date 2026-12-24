# Palco Aceso — manual de identidade visual

**Palco Aceso** é o painel que a banda usa no celular para controlar as luzes T40C e saber, durante o show, se alguma está ficando sem bateria. A marca nasce dessa ideia: **nenhuma luz apaga no meio do show**.

Link do painel: https://rafalibrenz.github.io/palco-aceso/

---

## 1. Personalidade

| Somos | Não somos |
|---|---|
| Direto: uma ação por botão, palavras curtas | Técnico: nada de "BLE", "GATT", "característica" na tela |
| Calmo: avisa sem assustar, e diz o que fazer | Alarmista: vermelho só quando é preciso agir |
| De palco: escuro, quente, com cor de luz de verdade | De escritório: azul corporativo, fundo branco |
| Da banda: tom de quem está junto na passagem de som | Genérico: textos de manual de fábrica |

### Voz e escrita

- **Português do Brasil, frases curtas, verbo no começo.** "Adicionar luz", "Salvar cena", "Já cuidei".
- **Diga o que aconteceu e o que fazer.** Bom: "Fundo direita caiu de 100 para 75. Ponha no carregador." Ruim: "Erro de bateria".
- **Números como a luz mostra:** "100%", "3200K", "320°". Sem casas decimais.
- **Sem exclamação e sem emoji** nos avisos. O alerta já chama atenção pela cor.
- Os nomes das luzes são da banda ("Frente esquerda", "L3 Fundos"): mostre-os exatamente como foram escritos.

---

## 2. Logotipo

### Símbolo

Dois refletores no alto, com fachos que se cruzam sobre o palco: o **âmbar** é a luz quente da frente, o **magenta** é a luz colorida do fundo. É o mesmo arranjo que a banda usa no show, com duas luzes na frente e duas atrás.

![Símbolo do Palco Aceso](/_blob/385b37594ece6d0434a7bd237c186829)

Arquivo: `assets/Logos/palco-aceso-simbolo.svg` (quadrado de 512, cantos de 22%).

### Assinatura

A assinatura junta o símbolo ao nome, escrito em **Bricolage Grotesque ExtraBold (800)**, com espaçamento de −2%. "Palco" vai na cor `texto` e "Aceso" na cor `ambar`. A altura do símbolo é igual a 1,6 vez a altura das maiúsculas, e o espaço entre os dois é meia altura do símbolo. Veja o componente **Assinatura**.

- **Horizontal:** a versão principal. Largura mínima de 120px (`assinatura-minima`).
- **Vertical:** o símbolo em cima e o nome embaixo, centralizado. Para formatos quadrados (perfil, adesivo).
- **Só o símbolo:** ícone da aba, ícone na tela inicial do celular e avatar. Mínimo de 16px (`simbolo-minimo`).

### Versões de cor

| Versão | Quando usar | Arquivo |
|---|---|---|
| Colorida, com quadrado escuro | Padrão, em qualquer fundo | `palco-aceso-simbolo.svg` |
| Branca, sem quadrado | Sobre fotos escuras ou fundos coloridos | `palco-aceso-simbolo-branco.svg` |
| Preta, sem quadrado | Impressão em uma cor, carimbo, fundo claro | `palco-aceso-simbolo-preto.svg` |

### Área de proteção

Deixe livre, em volta da assinatura, um espaço igual à **largura de um refletor do símbolo** (cerca de 13% da largura do símbolo). Nada de texto, borda ou outra marca dentro dessa área.

### Usos incorretos

- Não troque as cores dos fachos nem inverta âmbar e magenta.
- Não aplique sombra, contorno, brilho ou degradê novo.
- Não estique, não gire e não incline.
- Não escreva o nome em outra fonte ou com só a inicial maiúscula diferente ("palco aceso", "PALCO ACESO" fora de títulos de cartaz).
- Não coloque o símbolo colorido sem o quadrado escuro sobre fundo claro: os fachos somem. Use a versão preta.

---

## 3. Cores

A paleta vem das próprias luzes: o fundo é o palco apagado, e as cores de destaque são a luz quente e a luz colorida.

| Token | Palco (escuro) | Uso |
|---|---|---|
| `palco` | #0C0D10 | Fundo principal |
| `palco-2` | #191B21 | Seções |
| `palco-3` | #23262E | Cartões e botões neutros |
| `linha` | #343945 | Bordas |
| `texto` | #F2F2F2 | Texto principal |
| `texto-suave` | #C9CCD3 | Textos de apoio |
| `texto-apagado` | #A9ADB7 | Legendas |
| `ambar` | #FFC85C | **Cor principal da marca** |
| `ambar-claro` | #FFE2A8 | Brilho e realces pequenos |
| `magenta` | #FF5BD6 | **Segunda cor da marca** |
| `roxo` | #C03CFF | Só no símbolo e em ilustração |

**Estados do cartão de luz** (servem para avisar, nunca para decorar):

| Token | Cor | Texto por cima | Significa |
|---|---|---|---|
| `ok` | #12713A | branco | Tudo certo |
| `atencao` | #F2B705 | #151515 | Bateria em queda |
| `alerta` | #C4161C | branco | Bateria caiu ou luz sem resposta |

Regras:

- **Proporção:** cerca de 80% de `palco`, `palco-2` e `palco-3`; 15% de texto; 5% de `ambar` e `magenta`. Luz é destaque, não fundo.
- O vermelho `alerta` é **reservado ao alerta de bateria**. Não use vermelho em botões, títulos ou peças de divulgação.
- Os estados também mudam de texto ("Tudo certo", "Bateria caiu") e o alerta pisca: quem não distingue bem as cores entende do mesmo jeito.
- O tema **Dia** existe para impressos e documentos em papel. Nele, o `ambar` (#B97800) só serve para textos grandes, de 24px para cima.

---

## 4. Tipografia

| Família | Uso | Pesos |
|---|---|---|
| **Bricolage Grotesque** | Nome da marca, títulos e os números grandes da bateria | 700 e 800 |
| **Figtree** | Todo o resto: botões, textos e legendas | 400, 500, 600 e 700 |

As duas são gratuitas (Google Fonts, licença OFL). A Bricolage tem personalidade de cartaz de show, e a Figtree é limpa e fácil de ler no escuro.

| Estilo | Fonte | Tamanho / entrelinha | Uso |
|---|---|---|---|
| `marca` | Bricolage 800 | 64 / 60 | Assinatura e capas |
| `titulo` | Bricolage 800 | 32 / 36 | Títulos |
| `numero` | Bricolage 800 | 42 / 46 | Nível da bateria (100%) |
| `secao` | Bricolage 700 | 17 / 22 | Títulos de seção do painel |
| `corpo` | Figtree 400 | 16 / 22 | Textos e mensagens |
| `botao` | Figtree 600 | 16 / 20 | Botões |
| `legenda` | Figtree 500 | 13 / 18 | Horários e rodapé |

Sem internet, o painel usa a fonte do sistema do celular. Ele continua legível, só perde a personalidade.

---

## 5. Formas e espaço

- **Cantos arredondados, nunca pílula:** `raio-m` (10px) em botões, `raio-g` (14px) em cartões, `raio-p` (8px) em campos.
- **Toque mínimo de 48px** (`toque-minimo`) em qualquer botão. O painel é usado no escuro, de pé, às vezes com uma mão só.
- **Espaçamento em passos de 4:** `espaco-1` (4) a `espaco-6` (24).
- **Sem sombras.** A separação entre camadas vem do tom (`palco` → `palco-2` → `palco-3`) e de uma borda `linha` de 1px.

---

## 6. Ícones e imagens

- O painel usa **poucos símbolos de texto** em vez de uma biblioteca de ícones: ⚙ (configurações), ✕ (remover), ⇄ (trocar Frente/Fundo), ↑ (subir), − e +.
- Fotos de divulgação: palco escuro, com a luz real das T40C em âmbar e magenta. Evite fotos com luz branca de flash.
- Nada de ilustrações com rostos ou mascotes: a marca é a luz.

---

## 7. Aplicações

- **Painel no celular:** fundo `palco`, assinatura pequena no topo à esquerda, botão principal em `branco-puro`.
- **Aba do navegador e tela inicial:** só o símbolo.
- **Adesivo para o case das luzes:** assinatura vertical, versão colorida com o quadrado escuro.
- **Cartaz ou post:** fundo `palco`, nome em `marca` com "Aceso" em `ambar`, fachos do símbolo grandes, cortando a margem.

---

## 8. Arquivos

| Arquivo | O que é |
|---|---|
| `assets/Logos/palco-aceso-simbolo.svg` | Símbolo colorido (padrão) |
| `assets/Logos/palco-aceso-simbolo-branco.svg` | Símbolo branco |
| `assets/Logos/palco-aceso-simbolo-preto.svg` | Símbolo preto |
| `tokens.json` | Cores, fontes, espaços e cantos |

A assinatura com o nome ainda é montada com a fonte ao vivo (componente **Assinatura**). Os arquivos SVG da assinatura, com o nome convertido em curvas, ainda não foram feitos.
