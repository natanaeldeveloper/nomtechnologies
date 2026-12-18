"""Gera as variações de estudo da marca em assets/logo/variacoes.
Uso: python3 tools/gerar-variacoes.py assets/logo/variacoes [caminho/Archivo.ttf]"""
import sys
OUT = sys.argv[1]
FONT = sys.argv[2] if len(sys.argv) > 2 else "fonts/Archivo.ttf"
INK, SUN, PAPER = "#0B2622", "#FFB21A", "#F3F5F1"

def arches(s, x0, n, square=False):
    """n arcos encadeados a partir de x0, altura 100, traço s."""
    a = s / 2; r = 50 - a; d = ""
    for i in range(n):
        x = x0 + a + 2 * r * i
        if square:
            d += f"M{x},100V{a}H{x+2*r}V100" if i == 0 else f"M{x},{a}H{x+2*r}V100"
        else:
            d += (f"M{x},100V50" if i == 0 else f"M{x},50") + f"A{r},{r} 0 0 1 {x+2*r},50V100"
    return d, x0 + s + 2 * r * n

def stroke(d, ink, s, extra=""):
    return f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{s}"{extra}/>'

def atual(ink):
    n, _ = arches(24, 0, 1); m, w = arches(24, 232, 2)
    return stroke(n + m, ink, 24) + f'<circle cx="166" cy="50" r="50" fill="{SUN}"/>', w

def linha(ink):
    n, _ = arches(13, 0, 1); m, w = arches(13, 232, 2)
    return stroke(n + m, ink, 13) + f'<circle cx="166" cy="50" r="43.5" fill="none" stroke="{SUN}" stroke-width="13"/>', w

def bloco(ink):
    n, _ = arches(38, 0, 1); m, w = arches(38, 224, 2)
    return stroke(n + m, ink, 38) + f'<circle cx="162" cy="50" r="50" fill="{SUN}"/>', w

def quadro(ink):
    n, _ = arches(24, 0, 1, True); m, w = arches(24, 232, 2, True)
    return stroke(n + m, ink, 24) + f'<circle cx="166" cy="50" r="50" fill="{SUN}"/>', w

def horizonte(ink):
    n, _ = arches(24, 0, 1); m, w = arches(24, 232, 2)
    return stroke(n + m, ink, 24) + f'<path d="M116,100V50A50,50 0 0 1 216,50V100Z" fill="{SUN}"/>', w

def caixa_alta(ink):
    N = "M12,100V0L88,100V0"
    M = "M248,100V0L324,72L400,0V100"
    return stroke(N + M, ink, 24) + f'<circle cx="174" cy="50" r="50" fill="{SUN}"/>', 412

def tipografica(ink):
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    f = instantiateVariableFont(TTFont(FONT), {"wdth": 125, "wght": 700})
    gs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm
    xh = f["OS/2"].sxHeight; sc = 100 / xh; x = 0; d = ""
    for ch in "nom":
        g = gs[cmap[ord(ch)]]; p = SVGPathPen(gs)
        g.draw(TransformPen(p, (sc, 0, 0, -sc, x, 100))); d += p.getCommands()
        x += (g.width - 14) * sc
    x += 6
    return f'<path d="{d}" fill="{ink}"/><circle cx="{x+17:.1f}" cy="83" r="17" fill="{SUN}"/>', x + 34

VARS = [("a-atual", atual), ("b-linha", linha), ("c-bloco", bloco), ("d-quadro", quadro),
        ("e-horizonte", horizonte), ("f-caixa-alta", caixa_alta), ("g-tipografica", tipografica)]
for name, fn in VARS:
    for tag, ink in (("", INK), ("-negativo", PAPER)):
        body, w = fn(ink)
        open(f"{OUT}/{name}{tag}.svg", "w").write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} 100" role="img" aria-label="nom">{body}</svg>\n')
