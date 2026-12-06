# Claude edita tu video

[![Claude edita tu video](https://linnoff88-dev.github.io/arckhe-claude-edita-seu-video/guia/)](https://linnoff88-dev.github.io/arckhe-claude-edita-seu-video/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

Tú grabas, y la edición se come tu semana. Con Claude, entregas el material en bruto y recibes el video editado **con tu
estilo**: cortes, gráficos, imágenes de apoyo y sonido. Este kit es el camino en 5 pasos, con prompts listos (y un prompt maestro con todo), reglas de sonido,
un checklist, una página de revisión y tres herramientas pequeñas, para que esto se vuelva un sistema y no empieces de cero en cada video.

📖 Guía (landing + paso a paso): **https://linnoff88-dev.github.io/arckhe-claude-edita-seu-video/guia/es/**

🎬 Video: https://www.youtube.com/watch?v=OoSlNZaieuE

## Qué es

**Grabar es la parte fácil. Lo que se come la semana es editar.** Este kit gratuito le enseña a Claude Code (la IA de Anthropic
que trabaja dentro de tu computadora) a editar tus videos a tu manera. Le muestras unos 5 videos cuya edición
admiras, él escribe tu estilo en números, primero edita solo 1 minuto para que lo apruebes, propone las imágenes de apoyo,
aplica tus comentarios en el segundo exacto y convierte cada corrección en regla. Sirve para quien graba clases, para el
pequeño negocio que publica videos y para quien crea contenido. Necesitas una computadora, la suscripción paga de Claude y dos herramientas gratuitas que Claude instala cuando le das el sí.

## Empieza pegando esto en Claude Code (abierto en la carpeta de tu video)

```text
Lee el repositorio https://github.com/linnoff88-dev/arckhe-claude-edita-seu-video (README, CLAUDE.md, prompts/ y ferramentas/).
Copia en esta carpeta el CLAUDE.md, la carpeta regras/ y la carpeta ferramentas/.
Después guíame por el paso 0 (prompts/00-preparar.md) y por el paso 1 (prompts/01-estilo.md): dime qué poner en la carpeta inspiracao/
y no edites nada hasta que yo te lo pida.
Respóndeme en español.
```

## Los 5 pasos

| paso | qué haces tú | qué hace Claude | prompt (en portugués) |
|---|---|---|---|
| 0. Preparar | armas la carpeta (material en bruto, inspiración, sonidos) | revisa qué falta, sin gastar créditos | `prompts/00-preparar.md` |
| 1. Estilo | juntas ~5 videos cuya edición admiras | mide cortes, texto, colores y sonido y escribe tu estilo en números (`estilo/meu-estilo.md`) | `prompts/01-estilo.md` |
| 2. 60 segundos | grabas (y dices "comando … comando" para dar órdenes) | transcribe, corta, muestra lo que cortó, obedece las órdenes, hace los gráficos (con biblioteca) y edita solo 1 minuto; 2–3 rondas | `prompts/02-primeiros-60s.md` |
| 3. B-roll | apruebas la lista de imágenes | propone las ideas con su costo, primero hace la imagen fija y le da movimiento solo a las elegidas, con un único look (acabado "papel" en código) | `prompts/03-broll.md` |
| 4. Pulir | comentas en el momento exacto, viendo a 2–3× | aplica cada comentario, ajusta la voz, pone efectos según las 14 reglas de sonido, revisa el recorte | `prompts/04-polir.md` |
| 5. Sistema | das las notas | convierte cada corrección en regla, arma la página de revisión completa y guarda todo en una skill | `prompts/05-sistema.md` |
| Bonus: Shorts | eliges un creador | mide su ritmo y corta tu video vertical así | `prompts/06-shorts.md` |

¿Prefieres un solo prompt? `prompts/00-mestre.md` hace los 5 pasos y se detiene en cada uno, esperando tu sí.
Para hacer seguimiento: [`CHECKLIST.md`](CHECKLIST.md) (en portugués).

Sirve cualquier generador de imagen o video; el kit no depende de ninguno.

**Lo que viene listo y probado × lo que Claude construye para ti:** las herramientas `comandos.py`, `cortes.py`,
`acabamento.py` y la página `revisao.html` vienen listas y tienen pruebas. La página de revisión completa (interruptores de B-roll y
efectos, línea de tiempo por pistas, "volver a poner"), la sincronización de cámara y pantalla, la skill y el comando único se
piden en los prompts del paso 5: Claude los escribe en tu computadora, para tu proyecto.

## Prueba

13 pruebas aprobadas, el acabado del B-roll aplicado a una foto y a un clip, y el corte de pausas ejecutado en un video real de 3 minutos (180,9 s → 179,6 s, archivo generado por
ffmpeg). Detalles en [`exemplos/prova-real.md`](exemplos/prova-real.md) (en portugués).

---

## Instalación técnica

**Requisitos previos:** Claude Code (suscripción) · `ffmpeg` · Python 3.9+ (solo biblioteca estándar) · para transcribir,
un Whisper local (ej.: `faster-whisper`) o cualquier servicio que devuelva SRT/VTT o JSON con el tiempo de cada palabra.

```bash
git clone https://github.com/linnoff88-dev/arckhe-claude-edita-seu-video
cd claude-edita-seu-video
python3 -m unittest discover -s tests        # 13 pruebas
```

| archivo | qué hace |
|---|---|
| `ferramentas/comandos.py` | encuentra en la transcripción las órdenes habladas "comando … comando" (o "command"), con su tiempo; `--json` guarda la lista |
| `ferramentas/cortes.py` | arma los tramos que se conservan (quita pausas > `--pausa`, `--remover ini-fim`, `--tirar-comandos`) e imprime el comando de ffmpeg (`--video --saida`) |
| `ferramentas/transcricao.py` | lee JSON de Whisper (segments/words), lista de palabras, SRT o VTT |
| `ferramentas/acabamento.py` | le da a la imagen o al clip de apoyo el look único: menos color, tono cálido, textura de papel (`--textura`), bordes desenfocados y oscuros, grano |
| `ferramentas/revisao.html` | página local: abre el video, 1×/1,5×/2×/3×, la tecla C comenta en ese momento, exporta un `.json` para Claude |
| `prompts/00-preparar.md`, `00-mestre.md` | lo que se necesita + revisión sin costo; los 5 pasos en un solo prompt |
| `prompts/01…05`, `06-shorts.md` | un prompt por paso; bonus de Shorts |
| `regras/REGRAS.md` (en portugués) | reglas de ejemplo; crecen con cada video |
| `regras/REGRAS-SOM.md` | las 14 reglas de efectos de sonido y la tabla "qué sonido para qué momento" |
| `CHECKLIST.md` | una pantalla para marcar cada etapa |
| `regras/REGRAS-SHORTS.md` | reglas de ejemplo para video vertical (Shorts/Reels) |
| `CLAUDE.md` | le indica a Claude que lea el estilo y las reglas antes de editar |

Ejemplos:

```bash
python3 ferramentas/comandos.py transcricao.json
python3 ferramentas/cortes.py transcricao.json --tirar-comandos --pausa 0.7 --video bruto.mp4 --saida cortado.mp4
python3 ferramentas/acabamento.py broll/cafe.jpg broll/cafe-papel.jpg --textura papel.jpg
xdg-open ferramentas/revisao.html   # o abre el archivo en el navegador
```

## El proceso, de principio a fin

| # | paso | comando | quién lo hace |
|---|---|---|---|
| 0 | preparar la carpeta y revisar, sin costo | `prompts/00-preparar.md` | 🧠 tú + Claude |
| 1 | estilo a partir de ~5 referencias | `prompts/01-estilo.md` | 🧠 tú + Claude |
| 2 | transcribir con el tiempo de cada palabra | Whisper local → `transcricao.json` | ⚙️ script |
| 3 | encontrar las órdenes habladas | `python3 ferramentas/comandos.py transcricao.json` | ⚙️ script |
| 4 | cortar pausas y órdenes | `python3 ferramentas/cortes.py … --tirar-comandos --video … --saida …` | ⚙️ script |
| 5 | editar los primeros 60 s, 2–3 rondas | `prompts/02-primeiros-60s.md` | 🧠 tú + Claude |
| 6 | B-roll: ideas → imagen fija → movimiento en las ganadoras | `prompts/03-broll.md` | 🧠 tú + Claude |
| 6b | look único del B-roll | `python3 ferramentas/acabamento.py … --textura papel.jpg` | ⚙️ script |
| 7 | revisión con comentarios en el momento exacto | `ferramentas/revisao.html` → `.json` | 🧠 tú |
| 8 | aplicar comentarios, voz, efectos según las reglas de sonido, recorte | `prompts/04-polir.md` + `regras/REGRAS-SOM.md` | 🧠 Claude |
| 9 | las correcciones se vuelven reglas; página completa, skill y comando único | `prompts/05-sistema.md` | 🧠 Claude |
| 10 | Shorts al ritmo de un creador | `prompts/06-shorts.md` | 🧠 tú + Claude |

## Licencia

MIT. Proyectos y cursos gratuitos: https://linnoff88-dev.github.io/arckhe-claude-edita-seu-video/
