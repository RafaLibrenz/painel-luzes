# Cartão de luz

Um cartão por luz, com o nome que a banda deu, o nível da bateria em números grandes e o estado em palavras.

- **Tudo certo:** fundo `ok`, texto branco.
- **Bateria em queda:** fundo `atencao`, texto #151515.
- **Bateria caiu:** fundo `alerta`, texto branco; no painel, o cartão pisca até alguém tocar em "Já cuidei" ou o nível subir.
- **Sem resposta:** cinza com borda tracejada, porque a luz pode estar só desligada.
- O nível usa o estilo `numero` (Bricolage 800, 42px); o estado sempre vem escrito, nunca só pela cor.
- Botões dentro do cartão: fundo preto a 35%, altura mínima de 40px, cantos `raio-m`.
