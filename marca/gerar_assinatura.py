#!/usr/bin/env python3
"""Gera a assinatura horizontal do Palco Aceso em SVG, com o nome convertido em curvas.
Uso: PYTHONPATH=<pasta do fonttools> python3 gerar_assinatura.py <BricolageGrotesque.ttf>"""
import sys, re, pathlib
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

AQUI = pathlib.Path(__file__).resolve().parent
fonte = instantiateVariableFont(TTFont(sys.argv[1]), {'wght': 800, 'opsz': 96, 'wdth': 100})
upm = fonte['head'].unitsPerEm
cmap, gs, hmtx = fonte.getBestCmap(), fonte.getGlyphSet(), fonte['hmtx']

# kerning do GPOS (pares), já resolvido para o peso 800
kern = {}
for lk in fonte['GPOS'].table.LookupList.Lookup:
    for st in lk.SubTable:
        if lk.LookupType == 9: st = st.ExtSubTable
        if getattr(st, 'LookupType', lk.LookupType) != 2: continue
        cov = st.Coverage.glyphs
        if st.Format == 1:
            for i, g1 in enumerate(cov):
                for pv in st.PairSet[i].PairValueRecord:
                    v = getattr(pv.Value1, 'XAdvance', 0) or 0
                    kern.setdefault((g1, pv.SecondGlyph), v)
        else:
            c1, c2 = st.ClassDef1.classDefs, st.ClassDef2.classDefs
            for g1 in cov:
                r = st.Class1Record[c1.get(g1, 0)]
                for g2 in gs.keys():
                    v = getattr(r.Class2Record[c2.get(g2, 0)].Value1, 'XAdvance', 0) or 0
                    if v: kern.setdefault((g1, g2), v)

TAM, ESP = 122, -0.02          # tamanho em px e espaçamento da marca (−2%)
esc = TAM / upm
def palavra(txt, x0, base, cor):
    pen = SVGPathPen(gs); x = 0; nomes = [cmap[ord(c)] for c in txt]
    for i, g in enumerate(nomes):
        gs[g].draw(TransformPen(pen, (esc, 0, 0, -esc, x0 + x * esc, base)))
        x += hmtx[g][0] + ESP * upm + (kern.get((g, nomes[i + 1]), 0) if i + 1 < len(nomes) else 0)
    d = re.sub(r'(\d+\.\d{2})\d+', r'\1', pen.getCommands())
    return f'<path fill="{cor}" d="{d}"/>', (x - ESP * upm) * esc

cap = fonte['OS/2'].sCapHeight * esc
SIMB, PAD, GAP, LIN = 200, 38, 50, 116        # símbolo 200px, linhas a 0,95 do tamanho
topo = PAD + (SIMB - (cap + LIN)) / 2          # bloco do texto centrado no símbolo
p1, w1 = palavra('Palco', PAD + SIMB + GAP, topo + cap, '#f2f2f2')
p2, w2 = palavra('Aceso', PAD + SIMB + GAP, topo + cap + LIN, '#ffc85c')
L, A = round(PAD + SIMB + GAP + max(w1, w2) + PAD * 1.6), SIMB + 2 * PAD

simb = (AQUI / 'project/assets/Logos/palco-aceso-simbolo.svg').read_text()
interno = re.search(r'<svg[^>]*>(.*)</svg>', simb, re.S).group(1)
interno = re.sub(r'\s*<!--.*?-->', '', interno)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {L} {A}" width="{L}" height="{A}" role="img" aria-label="Palco Aceso">
<rect width="{L}" height="{A}" rx="28" fill="#0c0d10"/>
<svg x="{PAD}" y="{PAD}" width="{SIMB}" height="{SIMB}" viewBox="0 0 512 512">{interno}</svg>
{p1}
{p2}
</svg>
'''
saida = AQUI / 'project/assets/Logos/palco-aceso-assinatura.svg'
saida.write_text(svg)
print(saida.name, L, 'x', A, len(svg), 'bytes; kerning:', {k: v for k, v in kern.items() if k in [(cmap[ord(a)], cmap[ord(b)]) for w in ('Palco', 'Aceso') for a, b in zip(w, w[1:])]})
