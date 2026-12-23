<p align="center">
  <a href="https://rafalibrenz.github.io/palco-aceso/"><img src="palco-aceso-assinatura.svg" alt="Palco Aceso" width="420"></a>
</p>

<p align="center"><b>Nenhuma luz apaga no meio do show.</b></p>

<p align="center"><a href="https://rafalibrenz.github.io/palco-aceso/">rafalibrenz.github.io/palco-aceso</a></p>

---

**Palco Aceso** é um painel no celular para controlar as luzes **Sutefoto T40C** que a banda usa no palco: duas na frente e duas no fundo, presas no alto. O app da fábrica não mostra a bateria. O Palco Aceso mostra, e avisa quando alguma luz começa a descarregar, antes que ela apague no meio do show.

## O que ele faz

- **Bateria de cada luz**, em números grandes (100, 75, 50, 25), com aviso quando o nível cai. O cartão fica amarelo e depois vermelho, e o vermelho pisca até alguém tocar em "Já cuidei".
- **Cores e brancos**: botões prontos e um ajuste fino de cor, saturação e brilho, com botões de − e + para mudar de 1 em 1.
- **Frente, Fundo, Todas ou uma luz só**: muda a cor de um grupo inteiro ou de uma luz específica.
- **Cenas**: guardam a cor de cada luz e voltam tudo com um toque.
- **Código das cenas**: quem digita o mesmo código em outro celular vê as mesmas cenas, cores, nomes das luzes e grupos.
- **Configurações** (⚙): aviso sonoro, que vem desligado, e um editor para criar, mudar e reordenar as cores.

## Como usar

1. Abra o link no **Chrome do Android** ou do computador, com o Bluetooth ligado.
2. Ligue as luzes e feche o app SS LED, porque cada luz aceita só uma conexão por vez.
3. Toque em **Adicionar luz** uma vez para cada luz.
4. Toque no nome de cada luz para dar um nome a ela, e em **⇄** para trocar entre Frente e Fundo.

Para o Chrome reconectar sozinho às luzes que você já adicionou, ative estas duas opções em `chrome://flags` e reinicie o Chrome:

- `#enable-web-bluetooth-new-permissions-backend`
- `#enable-experimental-web-platform-features`

Para experimentar sem as luzes, abra [o modo demonstração](https://rafalibrenz.github.io/palco-aceso/?demo), que tem quatro luzes simuladas.

## Limites

- Funciona no Chrome do Android e no computador. No iPhone não funciona, porque o Safari não tem Bluetooth na web.
- A luz informa o nível de bateria em degraus de 25%, e não informa se está carregando.

---

Painel de controle em HTML para as luzes T40C da Sutefoto. Feito pelo meu amigo Cláudio, da Anthropic.
