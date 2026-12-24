#!/usr/bin/env python3
"""Monta o manual de identidade do Palco Aceso para impressão e gera o PDF com o Chrome."""
import json, re, subprocess, pathlib, markdown

AQUI = pathlib.Path(__file__).resolve().parent
P = AQUI / 'project'
SAIDA = AQUI / 'impressao'
SAIDA.mkdir(exist_ok=True)
PDF = AQUI / 'Palco-Aceso-manual-de-identidade.pdf'

BLOBS = {
    '/_blob/385b37594ece6d0434a7bd237c186829': '../project/assets/Logos/palco-aceso-simbolo.svg',
    '/_blob/cccf22fbc644c04855562ff0abb52a53': '../project/assets/Logos/palco-aceso-simbolo-branco.svg',
    '/_blob/c27fa8db8b5493454215c24a02318a75': '../project/assets/Logos/palco-aceso-simbolo-preto.svg',
}
FONTES = ('<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700..800'
          '&family=Figtree:wght@400..700&display=swap" rel="stylesheet">')

tok = json.loads((P / 'tokens.json').read_text())
tema = tok['color']['themes'][0]['id']
vars_ = [f"--{t['name']}:{t['value'][tema] if isinstance(t['value'], dict) else t['value']}" for t in tok['color']['tokens']]
for fam in ('spacing', 'radius', 'size'):
    vars_ += [f"--{t['name']}:{t['value']}" for t in tok[fam]['tokens']]
vars_ += [f"--font-{k}:{v}" for k, v in tok['type']['families'].items()]
RAIZ = ':root{' + ';'.join(vars_) + '}'

def troca_blobs(s):
    for b, f in BLOBS.items():
        s = s.replace(b, f)
    return s

# cada exemplo vira uma página própria, carregada num iframe (assim os estilos não se misturam)
exemplos = []
for nome in ('Assinatura', 'CartaoDeLuz', 'BotoesDeCor'):
    src = (P / 'components' / nome / 'preview.html').read_text()
    alt = int(re.search(r'height=(\d+)', src.splitlines()[0]).group(1))
    corpo = troca_blobs('\n'.join(src.splitlines()[1:]))
    (SAIDA / f'ex-{nome}.html').write_text(
        f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTES}<style>{RAIZ}'
        'html{-webkit-print-color-adjust:exact;print-color-adjust:exact}</style></head><body>'
        f'{corpo}</body></html>')
    guia = markdown.markdown((P / 'components' / nome / 'README.md').read_text(), extensions=['tables'])
    exemplos.append((nome, alt, guia))

md = (P / 'README.md').read_text()
md = md.split('\n', 1)[1]  # o título vai na capa
texto = troca_blobs(markdown.markdown(md, extensions=['tables']))
texto = texto.replace('<img alt="Símbolo do Palco Aceso"', '<img class="simb" alt="Símbolo do Palco Aceso"')

blocos_ex = ''.join(
    f'<section class="ex">{guia}<iframe src="ex-{n}.html" style="height:{(470 if n == "Assinatura" else a + 20)}px" scrolling="no"></iframe></section>'
    for n, a, guia in exemplos)

logos = ''.join(
    f'<figure style="background:{fundo}"><img src="../project/assets/Logos/{arq}" alt=""><figcaption>{leg}</figcaption></figure>'
    for arq, fundo, leg in (
        ('palco-aceso-simbolo.svg', 'var(--palco)', 'Colorido · padrão'),
        ('palco-aceso-simbolo.svg', '#f6f4ef', 'Colorido sobre fundo claro'),
        ('palco-aceso-simbolo-branco.svg', '#8f2a7d', 'Branco · sobre cor ou foto'),
        ('palco-aceso-simbolo-preto.svg', '#f6f4ef', 'Preto · impressão em uma cor'),
    ))

cores = ''.join(
    f'<div class="cor"><span style="background:{t["value"][tema]}"></span><b>{t["name"]}</b><i>{t["value"][tema].upper()}</i></div>'
    for t in tok['color']['tokens'])

html = f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Palco Aceso — manual de identidade visual</title>
{FONTES}<style>{RAIZ}
@page{{size:A4;margin:0}}
html{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{margin:0;background:var(--palco);color:var(--texto);font:11pt/1.5 var(--font-texto)}}
.pg{{padding:18mm 18mm 16mm}}
.capa{{height:297mm;box-sizing:border-box;position:relative;overflow:hidden;break-after:page;background:var(--palco)}}
.capa .fx{{position:absolute;right:-10mm;top:0;width:150mm}}
.capa .tx{{position:absolute;left:18mm;bottom:30mm;width:120mm}}
.capa h1{{font:800 76pt/.92 var(--font-display);letter-spacing:-.02em;margin:0}}
.capa h1 b{{color:var(--ambar)}}
.capa p{{margin:8mm 0 0;font-size:13pt;color:var(--texto-suave)}}
.capa small{{display:block;margin-top:3mm;font-size:10pt;color:var(--texto-apagado)}}
h2{{font:800 22pt/1.1 var(--font-display);margin:10mm 0 4mm;letter-spacing:-.01em;break-after:avoid}}
h2:first-child{{margin-top:0}}
h3{{font:700 13pt var(--font-display);margin:6mm 0 2mm;break-after:avoid}}
p,li{{color:var(--texto-suave)}} strong{{color:var(--texto)}} code{{font-size:.9em;color:var(--ambar-claro)}}
a{{color:var(--ambar)}} hr{{border:0;border-top:1px solid var(--linha);margin:8mm 0}}
table{{width:100%;border-collapse:collapse;margin:3mm 0 5mm;font-size:9.5pt;break-inside:avoid}}
th{{text-align:left;font-weight:700;color:var(--texto);background:var(--palco-2);padding:2mm 3mm}}
td{{padding:2mm 3mm;border-top:1px solid var(--linha);color:var(--texto-suave)}}
img.simb{{width:42mm;border-radius:22%;display:block;margin:4mm 0}}
.quebra{{break-before:page}}
.logos{{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin:4mm 0 8mm}}
figure{{margin:0;border-radius:4mm;padding:8mm;display:flex;flex-direction:column;align-items:center;gap:3mm;border:1px solid var(--linha)}}
figure img{{width:34mm}} figcaption{{font-size:9pt;color:var(--texto-apagado)}}
figure[style*="f6f4ef"] figcaption{{color:#555963}} figure[style*="8f2a7d"] figcaption{{color:#fff}}
.cores{{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:4mm 0}}
.cor{{background:var(--palco-2);border-radius:3mm;padding:2.5mm;display:grid;grid-template-columns:12mm 1fr;column-gap:3mm;align-items:center;break-inside:avoid}}
.cor span{{grid-row:span 2;height:12mm;border-radius:2mm;border:1px solid var(--linha)}} .cor b{{font-size:9.5pt}} .cor i{{font-style:normal;font-size:8.5pt;color:var(--texto-apagado)}}
.ex{{break-inside:avoid;margin-bottom:8mm}} .ex h1{{font:700 14pt var(--font-display);margin:0 0 2mm}}
iframe{{width:100%;border:0;border-radius:3mm;background:var(--palco);display:block;margin-top:3mm}}
.tipo{{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin:4mm 0}}
.tipo div{{background:var(--palco-2);border-radius:3mm;padding:5mm}}
.tipo .d{{font:800 30pt/1 var(--font-display)}} .tipo .t{{font:600 22pt/1.1 var(--font-texto)}}
.fim{{break-before:page;height:297mm;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:4mm}}
.fim img{{width:48mm;margin-bottom:6mm}} .fim p{{margin:0;color:var(--texto-suave);font-size:13pt}} .fim a{{font:800 24pt var(--font-display);color:var(--ambar);text-decoration:none}} .fim small{{margin-top:10mm;color:var(--texto-apagado)}}
.pg{{padding-bottom:0}}
.tipo small{{display:block;margin-top:3mm;color:var(--texto-apagado);font-size:9pt}}
</style></head><body>
<section class="capa">
<svg class="fx" viewBox="0 0 512 620" aria-hidden="true">
 <polygon points="140,40 168,40 300,620 40,620" fill="#ffc85c" opacity=".85"/>
 <polygon points="344,40 372,40 480,620 220,620" fill="#ff5bd6" opacity=".85"/>
 <rect x="120" y="0" width="68" height="44" rx="12" fill="#f2f2f2"/><rect x="324" y="0" width="68" height="44" rx="12" fill="#f2f2f2"/>
</svg>
<div class="tx"><h1>Palco<br><b>Aceso</b></h1><p>Manual de identidade visual</p><small>Nenhuma luz apaga no meio do show.</small></div>
</section>
<main class="pg">
{texto}
<h2 class="quebra">Símbolo em uso</h2>
<div class="logos">{logos}</div>
<h2>Paleta completa</h2>
<div class="cores">{cores}</div>
<h2>Famílias tipográficas</h2>
<div class="tipo"><div><div class="d">Palco Aceso</div><small>Bricolage Grotesque · ExtraBold 800 · títulos, nome e números</small></div>
<div><div class="t">Adicionar luz</div><small>Figtree · 400 a 700 · botões, textos e legendas</small></div></div>
<h2>Exemplos no painel</h2>
{blocos_ex}
</main>
<section class="fim"><img src="../project/assets/Logos/palco-aceso-simbolo.svg" alt=""><p>O painel está no ar em</p>
<a href="https://rafalibrenz.github.io/palco-aceso/">rafalibrenz.github.io/palco-aceso</a><small>Nenhuma luz apaga no meio do show.</small></section></body></html>'''
(SAIDA / 'manual.html').write_text(html)

subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                '--virtual-time-budget=15000', '--run-all-compositor-stages-before-draw',
                f'--print-to-pdf={PDF}', (SAIDA / 'manual.html').as_uri()],
               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print(PDF.name, PDF.stat().st_size, 'bytes')
