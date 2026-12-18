import sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = sys.argv[1]
INK, SUN, PAPER = "#0B2622", "#FFB21A", "#F3F5F1"
S = 24  # stroke
def mark(ink, sun, dx=0, dy=0):
    a, r = S/2, 50 - S/2
    n = f"M{a},100V50A{r},{r} 0 0 1 {100-a},50V100"
    mx = 232
    m = (f"M{mx+a},100V50A{r},{r} 0 0 1 {mx+a+2*r},50V100"
         f"M{mx+a+2*r},50A{r},{r} 0 0 1 {mx+a+4*r},50V100")
    return (f'<g transform="translate({dx},{dy})"><path d="{n}{m}" fill="none" stroke="{ink}" stroke-width="{S}"/>'
            f'<circle cx="166" cy="50" r="50" fill="{sun}"/></g>')
MW = 232 + S + 4*(50 - S/2)  # mark width

f = TTFont("fonts/Archivo.ttf")
f = instantiateVariableFont(f, {"wdth": 125, "wght": 500})
gs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm
def text(s, size, x, y, fill, track=0.0):
    sc = size/upm; d = []; cx = x
    for ch in s:
        g = gs[cmap[ord(ch)]]
        p = SVGPathPen(gs); g.draw(TransformPen(p, (sc,0,0,-sc,cx,y)))
        d.append(p.getCommands()); cx += g.width*sc + track*size
    return f'<path d="{"".join(d)}" fill="{fill}"/>', cx - track*size - x
def svg(w, h, body, bg=None, pad=0):
    r = f'<rect x="{-pad}" y="{-pad}" width="{w+2*pad}" height="{h+2*pad}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-pad} {w+2*pad} {h+2*pad}" role="img" aria-label="NOM Technologies">{r}{body}</svg>\n'
def save(name, s): open(f"{OUT}/{name}", "w").write(s)

for tag, ink, bg in (("", INK, None), ("-negativo", PAPER, None)):
    save(f"nom-marca{tag}.svg", svg(MW, 100, mark(ink, SUN)))
    # stacked: TECHNOLOGIES justified to mark width
    word = "TECHNOLOGIES"; size = 30
    _, w0 = text(word, size, 0, 0, ink)
    tr = (MW - w0)/(len(word)-1)/size
    t, _ = text(word, size, 0, 100+26+size*0.70, ink, tr)
    save(f"nom-assinatura-vertical{tag}.svg", svg(MW, 100+26+size*0.70, mark(ink, SUN)+t))
    t, w = text("technologies", 62, MW+34, 100, ink, 0.0)
    save(f"nom-assinatura-horizontal{tag}.svg", svg(MW+34+w, 118, mark(ink, SUN)+t))
save("nom-marca-mono.svg", svg(MW, 100, mark(INK, INK)))

# symbol: first two shapes of the mark, arch + sun
def symbol(ink, sun, bg=None, radius=0):
    a, r = 12, 38
    arch = f'<path d="M{a},100V50A{r},{r} 0 0 1 {a+2*r},50V100" fill="none" stroke="{ink}" stroke-width="24"/>'
    dot = '<circle cx="166" cy="50" r="50" fill="%s"/>' % sun
    b = f'<rect width="320" height="320" rx="{radius}" fill="{bg}"/>' if bg else ""
    vb = "0 0 320 320" if bg else "0 0 216 100"
    g = f'<g transform="translate(52,110)">{arch}{dot}</g>' if bg else arch+dot
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="NOM">{b}{g}</svg>\n'
save("nom-simbolo.svg", symbol(INK, SUN))
save("nom-simbolo-app.svg", symbol(PAPER, SUN, INK, 72))
save("favicon.svg", symbol(PAPER, SUN, INK, 72))
