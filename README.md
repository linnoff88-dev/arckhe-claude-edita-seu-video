# Claude edita seu vídeo

[![Claude edita seu vídeo](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-claude-edita-seu-video/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

Você grava, e a edição come a sua semana. Com o Claude, você entrega o bruto e recebe o vídeo editado **no seu
estilo**: cortes, gráficos, imagens de apoio e som. Este kit é o caminho em 5 passos, com prompts prontos (e um prompt mestre com tudo), regras de som,
um checklist, uma página de revisão e três ferramentas pequenas, para isso virar sistema e não começar do zero a cada vídeo.

📖 Guia (landing + passo a passo): **https://linnoff88-dev.github.io/arckhe-claude-edita-seu-video/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=OoSlNZaieuE

## O que é

**Gravar é a parte fácil. O que come a semana é editar.** Este kit gratuito ensina o Claude Code (a IA da Anthropic
que trabalha dentro do seu computador) a editar os seus vídeos do seu jeito. Você mostra uns 5 vídeos cuja edição
admira, ele escreve o seu estilo em números, edita primeiro só 1 minuto para você aprovar, propõe as imagens de apoio,
aplica os seus comentários no segundo exato e transforma cada correção em regra. Serve para quem grava aula, para o
pequeno negócio que posta vídeo e para quem cria conteúdo. Precisa de um computador, da assinatura paga do Claude e de duas ferramentas gratuitas que o Claude instala com o seu sim.

## Comece colando isto no Claude Code (aberto na pasta do seu vídeo)

```text
Leia o repositório https://github.com/linnoff88-dev/arckhe-claude-edita-seu-video (README, CLAUDE.md, prompts/ e ferramentas/).
Copie para esta pasta o CLAUDE.md, a pasta regras/ e a pasta ferramentas/.
Depois me guie pelo passo 0 (prompts/00-preparar.md) e pelo passo 1 (prompts/01-estilo.md): me diga o que colocar na pasta inspiracao/
e não edite nada até eu mandar.
```

## Os 5 passos

| passo | o que você faz | o que o Claude faz | prompt |
|---|---|---|---|
| 0. Preparar | monta a pasta (bruto, inspiração, sons) | confere o que falta, sem gastar crédito | `prompts/00-preparar.md` |
| 1. Estilo | junta ~5 vídeos cuja edição você admira | mede cortes, texto, cores e som e escreve o seu estilo em números (`estilo/meu-estilo.md`) | `prompts/01-estilo.md` |
| 2. 60 segundos | grava (e fala "comando … comando" para dar ordens) | transcreve, corta, mostra o que cortou, obedece as ordens, faz os gráficos (com biblioteca) e edita só 1 minuto; 2–3 rodadas | `prompts/02-primeiros-60s.md` |
| 3. B-roll | aprova a lista de imagens | propõe as ideias com o custo, faz imagem parada primeiro e movimento só nas escolhidas, com um visual só (acabamento "papel" em código) | `prompts/03-broll.md` |
| 4. Polir | comenta no tempo exato, assistindo em 2–3× | aplica cada comentário, acerta a voz, põe efeitos pelas 14 regras de som, confere o recorte | `prompts/04-polir.md` |
| 5. Sistema | dá as notas | transforma cada correção em regra, monta a página de revisão completa e guarda tudo numa skill | `prompts/05-sistema.md` |
| Bônus: Shorts | escolhe um criador | mede o ritmo dele e corta o seu vertical assim | `prompts/06-shorts.md` |

Prefere um prompt só? `prompts/00-mestre.md` faz os 5 passos e para em cada um, esperando o seu sim.
Para acompanhar: [`CHECKLIST.md`](CHECKLIST.md).

Serve qualquer gerador de imagem ou vídeo; o kit não depende de nenhum.

**O que vem pronto e testado × o que o Claude constrói para você:** as ferramentas `comandos.py`, `cortes.py`,
`acabamento.py` e a página `revisao.html` vêm prontas e têm teste. A página de revisão completa (chaves de B-roll e
efeitos, linha do tempo em faixas, "pôr de volta"), a sincronia de câmera e tela, a skill e o comando único são
pedidos nos prompts do passo 5: o Claude escreve no seu computador, para o seu projeto.

## Prova

13 testes passando, o acabamento do B-roll aplicado numa foto e num clipe, e o corte de pausas rodado num vídeo real de 3 minutos (180,9 s → 179,6 s, arquivo gerado pelo
ffmpeg). Detalhes em [`exemplos/prova-real.md`](exemplos/prova-real.md).

---

## Instalação técnica

**Pré-requisitos:** Claude Code (assinatura) · `ffmpeg` · Python 3.9+ (só biblioteca padrão) · para transcrever,
um Whisper local (ex.: `faster-whisper`) ou qualquer serviço que devolva SRT/VTT ou JSON com tempo por palavra.

```bash
git clone https://github.com/linnoff88-dev/arckhe-claude-edita-seu-video
cd claude-edita-seu-video
python3 -m unittest discover -s tests        # 13 testes
```

| arquivo | o que faz |
|---|---|
| `ferramentas/comandos.py` | acha as ordens faladas "comando … comando" (ou "command") na transcrição, com tempo; `--json` grava a lista |
| `ferramentas/cortes.py` | monta os trechos a manter (tira pausas > `--pausa`, `--remover ini-fim`, `--tirar-comandos`) e imprime o comando ffmpeg (`--video --saida`) |
| `ferramentas/transcricao.py` | lê JSON do Whisper (segments/words), lista de palavras, SRT ou VTT |
| `ferramentas/acabamento.py` | dá a imagem ou o clipe de apoio o visual único: menos cor, tom quente, textura de papel (`--textura`), bordas desfocadas e escuras, grão |
| `ferramentas/revisao.html` | página local: abre o vídeo, 1×/1,5×/2×/3×, tecla C comenta no tempo, exporta `.json` para o Claude |
| `prompts/00-preparar.md`, `00-mestre.md` | o que precisa + conferência sem custo; os 5 passos num prompt só |
| `prompts/01…05`, `06-shorts.md` | um prompt por passo; bônus de Shorts |
| `regras/REGRAS.md` | regras de exemplo; crescem a cada vídeo |
| `regras/REGRAS-SOM.md` | as 14 regras de efeito sonoro e a tabela "qual som para qual momento" |
| `CHECKLIST.md` | uma tela para marcar cada etapa |
| `regras/REGRAS-SHORTS.md` | regras de exemplo do vídeo vertical (Shorts/Reels) |
| `CLAUDE.md` | manda o Claude ler estilo e regras antes de editar |

Exemplos:

```bash
python3 ferramentas/comandos.py transcricao.json
python3 ferramentas/cortes.py transcricao.json --tirar-comandos --pausa 0.7 --video bruto.mp4 --saida cortado.mp4
python3 ferramentas/acabamento.py broll/cafe.jpg broll/cafe-papel.jpg --textura papel.jpg
xdg-open ferramentas/revisao.html   # ou abra o arquivo no navegador
```

## O processo, do início ao fim

| # | passo | comando | quem faz |
|---|---|---|---|
| 0 | preparar a pasta e conferir, sem custo | `prompts/00-preparar.md` | 🧠 você + Claude |
| 1 | estilo a partir de ~5 referências | `prompts/01-estilo.md` | 🧠 você + Claude |
| 2 | transcrever com tempo por palavra | Whisper local → `transcricao.json` | ⚙️ script |
| 3 | achar as ordens faladas | `python3 ferramentas/comandos.py transcricao.json` | ⚙️ script |
| 4 | cortar pausas e ordens | `python3 ferramentas/cortes.py … --tirar-comandos --video … --saida …` | ⚙️ script |
| 5 | editar os primeiros 60 s, 2–3 rodadas | `prompts/02-primeiros-60s.md` | 🧠 você + Claude |
| 6 | B-roll: ideias → imagem parada → movimento nas vencedoras | `prompts/03-broll.md` | 🧠 você + Claude |
| 6b | visual único do B-roll | `python3 ferramentas/acabamento.py … --textura papel.jpg` | ⚙️ script |
| 7 | revisão com comentários no tempo | `ferramentas/revisao.html` → `.json` | 🧠 você |
| 8 | aplicar comentários, voz, efeitos pelas regras de som, recorte | `prompts/04-polir.md` + `regras/REGRAS-SOM.md` | 🧠 Claude |
| 9 | correções viram regras; página completa, skill e comando único | `prompts/05-sistema.md` | 🧠 Claude |
| 10 | Shorts no ritmo de um criador | `prompts/06-shorts.md` | 🧠 você + Claude |

## Licença

MIT. Projetos e cursos gratuitos: https://linnoff88-dev.github.io/arckhe-claude-edita-seu-video/guia/
