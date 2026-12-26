<p align="center">
  <a href="https://rafalibrenz.github.io/palco-aceso/"><img src="palco-aceso-assinatura.svg" alt="Palco Aceso" width="420"></a>
</p>

<p align="center"><b>Nenhuma luz apaga no meio do show.</b></p>

<p align="center"><a href="https://rafalibrenz.github.io/palco-aceso/">rafalibrenz.github.io/palco-aceso</a> · <a href="https://rafalibrenz.github.io/palco-aceso/manual.html"><b>Manual de instruções</b></a></p>

---

**Palco Aceso** é um painel no navegador para controlar as luzes **Sutefoto T40C** que a banda usa no palco: duas na frente e duas no fundo, presas no alto. O app da fábrica não mostra a bateria. O Palco Aceso mostra, avisa quando a bateria de alguma luz está acabando, e ainda toca cenas e playlists de luz durante o show.

## O que ele faz

### As luzes

- **Bateria de cada luz**, com aviso só quando importa. Em 50% o cartão fica amarelo; em 25% ele fica vermelho e pisca até alguém tocar em "Já cuidei".
- **Cor atual de cada luz** num quadrado no cartão. Nos brancos aparece a temperatura, como "2800K".
- **Reconexão automática**: se uma luz desligar ou sair do alcance, o painel tenta de novo sozinho e devolve a cor que ela tinha.
- **Luzes em uma linha**: a seta das luzes troca os cartões por um resumo com cor, potência e nome curto, em qualquer modo.
- **Grupos**: por padrão Frente e Fundo. No ✎ de cada luz dá para mudar o nome dela, escolher um ou mais grupos e criar, renomear ou apagar grupos. Cada grupo tem apagar (B), flash (F) e a potência do grupo. Na Montagem, segure e arraste um grupo para mudar a ordem.

### Cores

- **Botões prontos** de cores e brancos, e um **ajuste fino** de cor, saturação e potência, com − e + para mudar de 1 em 1.
- **Mandar para** um grupo, para todas ou para uma luz só. As luzes escolhidas ficam com a borda destacada.
- **Limite de 80%**: acima disso a luz esquenta. O painel para em 80% e, se você insistir, pergunta se quer liberar, só para aquela luz. Dá para desligar o limite nas configurações.

### Cenas e playlists

- **Cenas** guardam a cor de cada luz e voltam tudo com um toque. Aparecem em grade, com uma faixa de cor por grupo, o nome inteiro e o número do atalho.
- **Playlists** tocam cenas em sequência ou embaralhadas, com tempo de cena e de transição. Cada cena pode ter tempos específicos, e a ordem se muda com ↑ ↓. Tocar numa playlist já começa a tocar.
- **TAP**: toque no ritmo da música e a playlist passa a trocar de cena a cada 1, 2, 4, 8 ou 16 batidas. O ✕ volta aos tempos da playlist.
- **Branco do show**: um branco ajustado para o show de hoje, no topo da tela. Ajuste pela temperatura ou, em RGBCW, misturando os 5 LEDs para um branco mais azulado, mais avermelhado ou até bem colorido. As cenas que usam "Branco do show" mudam todas juntas quando você ajusta a temperatura ou a potência, até a que está tocando. Com o código de sincronização, ele muda junto em todos os aparelhos.

### Durante o show

- **Modo Show**: esconde tudo que edita ou apaga e deixa só os comandos de tocar. **Montagem** mostra tudo de volta.
- **BLACKOUT** apaga todas as luzes, e o segundo toque devolve o que estava. Cor ou cena escolhida no escuro só aparece ao voltar, e a playlist continua do ponto em que parou.
- **Seções que abrem e fecham**: toque no título. Cada modo lembra o que você deixou aberto. Com o código de sincronização, os outros aparelhos pegam essa arrumação ao abrir ou recarregar o painel.
- **STROBE** em todas as luzes ou só nas selecionadas.
- **FLASH**: enquanto você segura, todas ficam em branco forte. Ao soltar, voltam.
- **↶ Desfazer** volta as luzes ao que estavam antes do último comando.
- **Atalhos de teclado**:

  | Tecla | O que faz |
  |---|---|
  | Espaço | Tocar ou pausar a playlist |
  | → | Próxima cena |
  | 1 a 9 e 0 | Chamar uma cena |
  | B | Blackout, e de novo para voltar |
  | F (segure) | Flash |
  | S | Strobe em todas as luzes |
  | D | Strobe só nas luzes selecionadas |
  | C | Chase |
  | P | Fade para preto |
  | T | TAP |
  | Ctrl+Z | Desfazer |

### Compartilhar

- **☁ Sincronizar**: quem usa o mesmo código em outro aparelho vê as mesmas cenas, playlists, cores, nomes das luzes, grupos e Branco do show. As mudanças chegam aos outros aparelhos em instantes.
- **Kit do iluminador**: em ⚙, um botão carrega 20 cenas e 4 playlists prontas (entrada, balada, rock, pop, fala entre músicas, fim de música), com a frente no Branco do show. A demonstração já começa com elas.
- **Arquivo**: em ⚙, exporte as cenas, playlists, cores e grupos para um arquivo, ou importe de outro aparelho, juntando com as atuais ou substituindo tudo.

## Como usar

O passo a passo completo está no [manual de instruções](https://rafalibrenz.github.io/palco-aceso/manual.html). O resumo:

1. Abra o link no **Chrome do Android** ou do computador, com o Bluetooth ligado.
2. Ligue as luzes e feche o app SS LED, porque cada luz aceita só uma conexão por vez.
3. Toque em **Adicionar luz** uma vez para cada luz.
4. Toque no **✎** de cada luz para dar um nome e escolher o grupo.

Para o Chrome reconectar sozinho às luzes que você já adicionou, ative estas duas opções em `chrome://flags` e reinicie o Chrome:

- `#enable-web-bluetooth-new-permissions-backend`
- `#enable-experimental-web-platform-features`

Para experimentar sem as luzes, abra [o modo demonstração](https://rafalibrenz.github.io/palco-aceso/?demo), que tem quatro luzes simuladas. Nada do que você faz na demonstração é sincronizado.

## Limites

- Funciona no Chrome do Android e do computador. No iPhone não funciona, porque o Safari não tem Bluetooth na web.
- A luz informa o nível de bateria em degraus de 25%, e não informa se está carregando.

---

Feito pelo meu amigo Cláudio, da Anthropic.
