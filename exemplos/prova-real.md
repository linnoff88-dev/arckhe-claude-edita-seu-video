# Prova real (26/11/2026)

## 1. Testes do kit
`python3 -m unittest discover -s tests` → **13 testes, OK**. Cobrem: par "comando … comando" em PT e EN, dois comandos
na mesma fala, chave sem par (fecha no limite), pausa que vira corte, trecho removido, comando ffmpeg, leitura de
SRT/VTT/JSON do Whisper, a linha de comando de ponta a ponta, a página de revisão sem nada externo e o acabamento do B-roll (as 5
camadas no filtro e uma imagem gerada de verdade pelo ffmpeg).

## 2. Corte de pausas num vídeo de verdade
Vídeo de avatar de 3 minutos de um explicativo do ARCKHÉ AI, com a transcrição com tempo por palavra que o próprio
motor de vídeo gerou:

```
python3 ferramentas/cortes.py transcript-pt-b01.json --pausa 0.45 --video nei-pt-b01.mp4 --saida cortado.mp4
4 trechos · antes 03:00.40 · depois 02:59.58 · cortou 00:00.82
```

O comando ffmpeg impresso rodou e gerou `cortado.mp4`: **180,9 s → 179,6 s** (o script mede só a fala, 0,82 s de pausas; a diferença para os 1,3 s do arquivo é o silêncio antes da primeira e depois da última palavra, que também sai). Pouco corte porque voz de avatar
quase não tem pausa; numa gravação de câmera com hesitações o ganho é bem maior. O ponto da prova é que a cadeia
transcrição → trechos → ffmpeg funciona sem mexer à mão.

## 3. Acabamento do B-roll

`python3 ferramentas/acabamento.py quem-negocio.jpg saida.jpg` (uma das imagens do guia, 27/11/2026): à esquerda
como veio, à direita com menos cor, tom quente, bordas desfocadas e escuras e grão. Também rodou num clipe de 2 s
com áudio e textura de papel (`--textura`): saiu 640×360, áudio preservado.

![antes e depois](img/acabamento-antes-depois.jpg)

## 4. O jeito de editar
Os vídeos do ARCKHÉ AI já são montados assim: o Claude escreve o roteiro, monta as cenas em código, sincroniza tudo
com a transcrição da fala, confere quadro a quadro e segue regras escritas que crescem a cada vídeo. O vídeo que
explica este kit está sendo montado desse jeito.
