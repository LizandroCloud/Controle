"""Figuras do capítulo 4 (Kuphaldt, Lessons In Industrial Instrumentation, cap. 7), redesenhadas.

Documentos de instrumentação: PFD, P&ID, diagrama de malha, diagrama funcional e símbolos ISA-5.1.
Uso:  python gerar_figuras_cap04.py <pasta_de_saida>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_figuras import INK, LW, label, line, new, signal  # noqa: E402
from matplotlib.patches import Arc, Circle, FancyBboxPatch, Polygon, Rectangle, RegularPolygon  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)
STEAM = "#b05a1e"
FILL = "#eef3f8"


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ------------------------------------------------------------------ primitivas
def inst(ax, x, y, func, num="", loc="campo", shape="circulo", r=0.36):
    """Símbolo de instrumento ISA-5.1.

    loc: 'campo', 'painel' (sala de controle, frente), 'painel_tras', 'aux' (painel auxiliar, frente), 'aux_tras'.
    shape: 'circulo' (instrumento discreto), 'quadrado' (compartilhado/SDCD), 'hexagono' (computador), 'losango' (lógica).
    """
    z = 6
    if shape == "circulo":
        ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=1.4, zorder=z))
        hw = r
    elif shape == "quadrado":
        ax.add_patch(Rectangle((x - r, y - r), 2 * r, 2 * r, fc="white", ec=INK, lw=1.4, zorder=z))
        ax.add_patch(Circle((x, y), r, fc="none", ec=INK, lw=1.1, zorder=z))
        hw = r
    elif shape == "hexagono":
        ax.add_patch(RegularPolygon((x, y), 6, radius=r * 1.08, orientation=0.5236 / 1, fc="white", ec=INK,
                                    lw=1.4, zorder=z))
        hw = r * .95
    else:
        ax.add_patch(Polygon([(x - r * 1.1, y), (x, y + r * 1.1), (x + r * 1.1, y), (x, y - r * 1.1)],
                             closed=True, fc="white", ec=INK, lw=1.4, zorder=z))
        hw = r * .55
    ls = "--" if loc.endswith("tras") else "-"
    if loc.startswith("painel"):
        ax.plot([x - hw, x + hw], [y, y], color=INK, lw=1.1, ls=ls, zorder=z + 1)
    elif loc.startswith("aux"):
        for d in (.05, -.05):
            ax.plot([x - hw, x + hw], [y + d, y + d], color=INK, lw=1.0, ls=ls, zorder=z + 1)
    if func:
        if num:
            ax.text(x, y + r * .4, func, ha="center", va="center", fontsize=8, weight="bold", zorder=z + 2)
            ax.text(x, y - r * .42, num, ha="center", va="center", fontsize=7.5, zorder=z + 2)
        else:
            ax.text(x, y, func, ha="center", va="center", fontsize=8, weight="bold", zorder=z + 2)


def body(ax, x, y, s=0.25, kind="globo", vertical=False, fill="white"):
    """Corpo de válvula horizontal (ou vertical)."""
    def P(px, py):
        return (x + py, y + px) if vertical else (x + px, y + py)
    t1 = [P(-s, s * .6), P(-s, -s * .6), P(0, 0)]
    t2 = [P(s, s * .6), P(s, -s * .6), P(0, 0)]
    if kind == "borboleta":
        ax.plot(*zip(P(-s * .5, s * .7), P(-s * .5, -s * .7)), color=INK, lw=1.4, zorder=5)
        ax.plot(*zip(P(s * .5, s * .7), P(s * .5, -s * .7)), color=INK, lw=1.4, zorder=5)
        ax.plot(*zip(P(-s * .35, -s * .45), P(s * .35, s * .45)), color=INK, lw=1.4, zorder=5)
        return
    for t in (t1, t2):
        ax.add_patch(Polygon(t, closed=True, fc=fill, ec=INK, lw=1.4, zorder=5))
    if kind == "globo":
        ax.add_patch(Circle(P(0, 0), s * .16, fc=INK, ec=INK, zorder=6))
    elif kind == "esfera":
        ax.add_patch(Circle(P(0, 0), s * .32, fc="white", ec=INK, lw=1.3, zorder=6))
    elif kind == "gaveta":
        ax.plot(*zip(P(0, s * .6), P(0, -s * .6)), color=INK, lw=1.4, zorder=6)


def diaphragm(ax, x, y, h=.5):
    ax.plot([x, x], [y, y + h], color=INK, lw=1.4, zorder=5)
    ax.add_patch(Arc((x, y + h), .5, .4, theta1=0, theta2=180, color=INK, lw=1.4, zorder=5))
    ax.plot([x - .25, x + .25], [y + h, y + h], color=INK, lw=1.4, zorder=5)
    return (x, y + h + .2)


def pneumatic(ax, pts):
    """Sinal pneumático: linha cheia com traços duplos."""
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=INK, lw=1.1, zorder=2)
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5
        if L < .6:
            continue
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        for f in (.45, .55):
            cx, cy = x0 + f * (x1 - x0), y0 + f * (y1 - y0)
            px, py = -uy, ux
            ax.plot([cx + .1 * (px + ux), cx - .1 * (px + ux)], [cy + .1 * (py + uy), cy - .1 * (py + uy)],
                    color=INK, lw=1.1)


def drum(ax, x, y0, w, h, text=None, fs=8):
    ax.add_patch(FancyBboxPatch((x - w / 2, y0), w, h, boxstyle=f"round,pad=0,rounding_size={w / 2.2}",
                                fc=FILL, ec=INK, lw=LW, zorder=3))
    if text:
        label(ax, x, y0 + h / 2, text, ha="center", va="center", fontsize=fs, zorder=6)


def compressor(ax, x, y, w=1.4, h=1.4):
    """Compressor centrífugo: trapézio (sucção larga à esquerda)."""
    ax.add_patch(Polygon([(x - w / 2, y - h / 2), (x - w / 2, y + h / 2), (x + w / 2, y + h / 4),
                          (x + w / 2, y - h / 4)], closed=True, fc=FILL, ec=INK, lw=LW, zorder=4))
    label(ax, x, y, "Compressor", ha="center", va="center", fontsize=7.5, zorder=6)


def motor(ax, x, y, s=.5):
    ax.add_patch(Rectangle((x - s / 2, y - s / 2), s, s, fc="white", ec=INK, lw=1.4, zorder=4))
    label(ax, x, y, "M", ha="center", va="center", fontsize=9, zorder=6)


# ------------------------------------------------------------------ 4.1 PFD
def fig_pfd():
    fig, ax = new(8, 6.7, (-0.6, 12.6), (-0.6, 10.2))
    # evaporador encamisado
    ex, ey, ew, eh = 4.0, 1.0, 1.6, 3.0
    drum(ax, ex, ey, ew, eh, "Evaporador")
    ax.plot([ex - ew / 2 - .2, ex - ew / 2 - .2, ex + ew / 2 + .2, ex + ew / 2 + .2],
            [ey + eh * .8, ey + .5, ey + .5, ey + eh * .8], color=INK, lw=1.4, zorder=3)
    # vapor -> TV -> camisa ; condensado
    line(ax, [(-0.5, 3.0), (ex - ew / 2 - .2, 3.0)], color=STEAM, lw=1.6)
    label(ax, -0.5, 3.1, "vapor", fontsize=8, color=STEAM, va="bottom")
    body(ax, 1.6, 3.0)
    diaphragm(ax, 1.6, 3.0)
    inst(ax, 1.6, 4.2, "TV", r=.33)
    line(ax, [(ex + ew / 2 + .2, 1.7), (8.0, 1.7)], color=STEAM, lw=1.6)
    label(ax, 8.05, 1.7, "condensado", fontsize=8, va="center")
    inst(ax, ex + ew / 2 + .5, ey + eh - .2, "TT")
    ax.plot([ex + ew / 2, ex + ew / 2 + .14], [ey + eh - .2] * 2, color=INK, lw=1.1)
    # salmoura (fundo) com LV, alimentação
    line(ax, [(ex, ey), (ex, 0.2), (8.0, 0.2)])
    label(ax, 8.05, 0.2, "salmoura", fontsize=8, va="center")
    line(ax, [(-0.5, 0.6), (2.0, 0.6), (2.0, 1.6), (ex - ew / 2, 1.6)])
    label(ax, -0.5, 0.7, "solução", fontsize=8, va="bottom")
    body(ax, 1.0, 0.6)
    diaphragm(ax, 1.0, 0.6)
    inst(ax, 1.0, 1.8, "LV", r=.33)
    inst(ax, 2.4, 2.4, "LI")
    ax.plot([2.76, ex - ew / 2], [2.4, 2.4], color=INK, lw=1.1)
    # vapores -> compressor
    cx, cy = 5.6, 6.6
    line(ax, [(ex, ey + eh), (ex, cy), (cx - .7, cy)])
    inst(ax, ex - .7, 5.2, "FT")
    ax.plot([ex - .34, ex], [5.2, 5.2], color=INK, lw=1.1)
    compressor(ax, cx, cy)
    motor(ax, cx, cy - 1.3)
    ax.plot([cx, cx], [cy - 1.05, cy - .55], color=INK, lw=1.6)
    # knockout drum
    kx, ky, kw, kh = 9.0, 4.6, 1.5, 3.0
    drum(ax, kx, ky, kw, kh, "Tambor de\nseparação\n(knockout)", fs=7.5)
    line(ax, [(cx + .7, cy), (kx - kw / 2, cy)])
    inst(ax, 7.3, 7.5, "TI")
    ax.plot([7.3, 7.3], [7.14, cy], color=INK, lw=1.1)
    # topo: PT / PV
    line(ax, [(kx, ky + kh), (kx, 8.6), (12.2, 8.6)])
    inst(ax, 10.4, 9.25, "PT")
    ax.plot([10.4, 10.4], [8.89, 8.6], color=INK, lw=1.1)
    body(ax, 11.4, 8.6)
    diaphragm(ax, 11.4, 8.6, h=.4)
    inst(ax, 11.4, 9.65, "PV", r=.3)
    # fundo: água com LV, LT, LG
    line(ax, [(kx, ky), (kx, 3.6), (12.2, 3.6)])
    label(ax, 12.25, 3.6, "água", fontsize=8, va="center")
    body(ax, 10.8, 3.6)
    diaphragm(ax, 10.8, 3.6)
    inst(ax, 10.8, 4.75, "LV", r=.3)
    inst(ax, kx - kw / 2 - .6, ky + .4, "LT")
    ax.plot([kx - kw / 2 - .24, kx - kw / 2], [ky + .4] * 2, color=INK, lw=1.1)
    inst(ax, kx + kw / 2 + .6, ky + 1.2, "LG")
    ax.plot([kx + kw / 2 + .24, kx + kw / 2], [ky + 1.2] * 2, color=INK, lw=1.1)
    save(fig, "cap04_fig7_1_pfd")


# ------------------------------------------------------------------ 4.2 P&ID (malha 42)
def fig_pid():
    fig, ax = new(8, 6.2, (-0.6, 11.4), (-1.2, 7.4))
    cx, cy = 5.6, 2.6
    # evaporador (fundo) e tambor (direita) apenas esboçados
    drum(ax, 0.6, -1.0, 1.4, 2.6, "Evaporador", fs=7.5)
    drum(ax, 10.2, 1.4, 1.3, 2.6, "Tambor de\nseparação", fs=7)
    # sucção: evaporador -> FE -> compressor
    line(ax, [(0.6, 1.6), (0.6, cy), (cx - .7, cy)])
    # venturi FE-42
    vx = 2.0
    ax.add_patch(Polygon([(vx - .35, cy + .22), (vx, cy + .1), (vx + .35, cy + .22), (vx + .35, cy - .22),
                          (vx, cy - .1), (vx - .35, cy - .22)], closed=True, fc="white", ec=INK, lw=1.3, zorder=5))
    inst(ax, vx, 4.0, "FT", "42")
    ax.plot([vx - .15, vx - .15], [cy + .2, 3.66], color=INK, lw=.9)
    ax.plot([vx + .15, vx + .15], [cy + .2, 3.66], color=INK, lw=.9)
    inst(ax, vx, 5.9, "FIC", "42", loc="painel")
    signal(ax, [(vx, 4.36), (vx, 5.54)])
    compressor(ax, cx, cy)
    motor(ax, cx, cy - 1.3)
    ax.plot([cx, cx], [cy - 1.05, cy - .55], color=INK, lw=1.6)
    # descarga -> tambor
    line(ax, [(cx + .7, cy), (10.2 - .65, cy)])
    # reciclo: descarga -> FV-42 -> sucção
    rx1, rx2, ry = 3.4, 7.8, 4.2
    line(ax, [(rx2, cy), (rx2, ry), (rx1, ry), (rx1, cy)])
    body(ax, 5.6, ry)
    top = diaphragm(ax, 5.6, ry)
    inst(ax, 6.5, 4.75, "FV", "42", r=.32)
    ax.plot([5.85, 6.18], [ry + .55, 4.72], color=INK, lw=.9)
    pneumatic(ax, [(vx + .36, 5.9), (5.6, 5.9), (5.6, top[1])])
    # PDT-42 entre sucção e descarga
    inst(ax, 9.0, 5.9, "PDT", "42")
    ax.plot([8.75, 8.75, 3.0, 3.0], [5.62, 5.45, 5.45, cy], color=INK, lw=.9, zorder=1)
    ax.plot([9.1, 9.1], [5.55, cy], color=INK, lw=.9, zorder=1)
    label(ax, 3.05, 5.5, "L", fontsize=7, va="bottom")
    label(ax, 9.18, 4.0, "H", fontsize=7, va="center")
    signal(ax, [(9.0, 6.26), (9.0, 6.9), (vx, 6.9), (vx, 6.26)])
    # temperaturas: TT-41 (sucção) e TT-43 (descarga), registrador compartilhado TIR-41/43
    inst(ax, 4.4, 1.4, "TT", "41")
    ax.plot([4.4, 4.4], [1.76, cy], color=INK, lw=1.1)
    inst(ax, 8.7, 1.4, "TT", "43")
    ax.plot([8.7, 8.7], [1.76, cy], color=INK, lw=1.1)
    ax.add_patch(Rectangle((5.75, -1.05), 1.9, .9, fc="none", ec=INK, lw=1.3, zorder=5))
    inst(ax, 6.25, -.6, "TIR", "41", loc="painel", r=.34)
    inst(ax, 7.15, -.6, "TIR", "43", loc="painel", r=.34)
    signal(ax, [(4.4, 1.04), (4.4, -.6), (5.91, -.6)])
    signal(ax, [(8.7, 1.04), (8.7, -.6), (7.49, -.6)])
    label(ax, rx1 + .1, ry + .12, "reciclo", fontsize=7.5, va="bottom")
    save(fig, "cap04_fig7_2_pid")


# ------------------------------------------------------------------ 4.2 balões
def fig_baloes():
    fig, ax = new(8, 5.2, (-2.2, 9.8), (-1.0, 6.4))
    cols = [("campo", "Montado\nno campo"), ("painel", "Painel principal\nfrente"),
            ("painel_tras", "Painel principal\ntraseira"), ("aux", "Painel auxiliar\nfrente"),
            ("aux_tras", "Painel auxiliar\ntraseira")]
    rows = [("circulo", "Instrumento\ndiscreto"), ("quadrado", "Instrumento\ncompartilhado\n(SDCD)"),
            ("hexagono", "Função de\ncomputador"), ("losango", "Lógica\n(CLP)")]
    for j, (loc, t) in enumerate(cols):
        label(ax, 2 * j, 5.9, t, ha="center", va="center", fontsize=7.5)
    for i, (shape, t) in enumerate(rows):
        y = 4.5 - 1.6 * i
        label(ax, -1.2, y, t, ha="center", va="center", fontsize=7.5)
        for j, (loc, _) in enumerate(cols):
            inst(ax, 2 * j, y, "", loc=loc, shape=shape, r=.42)
    save(fig, "cap04_fig7_3_baloes")


# ------------------------------------------------------------------ 4.3 diagrama de malha
def term(ax, x, y, n, s=.28):
    ax.add_patch(Rectangle((x - s / 2, y - s / 2), s, s, fc="white", ec=INK, lw=1.0, zorder=6))
    label(ax, x, y, str(n), ha="center", va="center", fontsize=6.5, zorder=7)


def wire_pair(ax, pts_top, pts_bot):
    signal(ax, pts_top)
    signal(ax, pts_bot)


def fig_malha():
    fig, ax = new(9, 6.0, (-0.4, 14.4), (-0.6, 9.0))
    # moldura e colunas
    ax.add_patch(Rectangle((0, 0), 14, 8.4, fc="none", ec=INK, lw=1.5))
    ax.plot([0, 14], [7.6, 7.6], color=INK, lw=1.2)
    for xv in (6.0, 8.0, 11.0):
        ax.plot([xv, xv], [0, 7.6], color=INK, lw=1.2)
    label(ax, .15, 8.0, "Diagrama de malha: controle anti-surge do compressor (malha 42)", fontsize=8.5,
          va="center", weight="bold")
    for x, t in ((3.0, "Área de processo (campo)"), (7.0, "Caixa de\njunção JB-30"), (9.5, "Painel\n(traseira)"),
                 (12.5, "Painel\n(frente)")):
        label(ax, x, 7.2, t, ha="center", va="center", fontsize=7.5)
    # compressor
    compressor(ax, 1.6, 3.4, w=1.5, h=1.5)
    # PDT-42 (ação reversa)
    inst(ax, 1.4, 5.9, "PDT", "42")
    for yy, t in ((6.2, "H"), (5.6, "L")):
        ax.plot([1.04, .7], [yy, yy], color=INK, lw=.9)
        label(ax, .55, yy, t, fontsize=6.5, ha="center", va="center")
    label(ax, 1.4, 6.45, "0–200 psid  ↓ ação reversa", fontsize=6.5, ha="center", va="bottom")
    term(ax, 2.1, 6.1, "+")
    term(ax, 2.1, 5.7, "−")
    # FT-42 / FE-42
    inst(ax, 1.4, 1.2, "FT", "42")
    inst(ax, .4, .55, "FE", "42", r=.3)
    label(ax, 1.4, .62, "0–100 \"H₂O", fontsize=6.5, ha="center", va="top")
    term(ax, 2.1, 1.4, "+")
    term(ax, 2.1, 1.0, "−")
    # FY-42b (I/P) + FV-42
    inst(ax, 4.4, 4.4, "FY", "42b")
    label(ax, 3.9, 4.85, "I/P", fontsize=7, weight="bold", ha="right")
    term(ax, 5.1, 4.6, "+")
    term(ax, 5.1, 4.2, "−")
    body(ax, 4.4, 2.9)
    diaphragm(ax, 4.4, 2.9, h=.45)
    label(ax, 4.0, 2.9, "FV-42\nar-para-\nfechar", fontsize=6.5, ha="right", va="center")
    pneumatic(ax, [(4.4, 4.04), (4.4, 3.56)])
    label(ax, 4.55, 3.8, "3–15 psi", fontsize=6.5, va="center")
    # caixa de junção: terminais 8..16
    jb = {}
    for k, n in enumerate(range(8, 17)):
        y = 6.4 - .6 * k
        term(ax, 7.0, y, n)
        jb[n] = y
    # painel traseira: terminais 1..9 e FY-42a (extrator de raiz quadrada)
    pr = {}
    for k, n in enumerate(range(1, 10)):
        y = 6.4 - .6 * k
        term(ax, 8.6, y, n)
        pr[n] = y
    inst(ax, 10.1, 1.3, "FY", "42a")
    label(ax, 10.55, .85, "√", fontsize=10, ha="left", va="center")
    # painel frente: FIC-42
    inst(ax, 12.0, 2.3, "FIC", "42", loc="painel")
    for k in range(6):
        term(ax, 13.4, 6.4 - .6 * k, k + 1)
    label(ax, 12.0, 1.85, "0–1500 SCFM", fontsize=6.5, ha="center", va="top")

    def pair(y1, y2, xa, ya1, ya2):
        signal(ax, [(xa, y1), (6.5, y1), (6.5, ya1), (6.86, ya1)])
        signal(ax, [(xa, y2), (6.3, y2), (6.3, ya2), (6.86, ya2)])
    pair(6.1, 5.7, 2.24, jb[8], jb[9])           # PDT
    pair(4.6, 4.2, 5.24, jb[11], jb[12])         # FY-42b
    pair(1.4, 1.0, 2.24, jb[14], jb[15])         # FT
    for a_, b_ in ((8, 1), (9, 2), (11, 4), (12, 5), (14, 7), (15, 8)):
        signal(ax, [(7.14, jb[a_]), (8.46, pr[b_])])
    for a_, b_ in ((1, 1), (2, 2), (4, 3), (5, 4)):
        signal(ax, [(8.74, pr[a_]), (13.26, 6.4 - .6 * (b_ - 1))])
    signal(ax, [(8.74, pr[7]), (10.1, pr[7]), (10.1, 1.66)])
    signal(ax, [(10.46, 1.3), (12.9, 1.3), (12.9, 3.4), (13.26, 3.4)])
    label(ax, 3.2, 6.17, "CBL21  4–20 mA", fontsize=6.5, va="bottom")
    label(ax, 3.2, 1.47, "CBL23  4–20 mA", fontsize=6.5, va="bottom")
    label(ax, 5.35, 4.67, "CBL22", fontsize=6.5, va="bottom")
    save(fig, "cap04_fig7_4_diagrama_malha")


# ------------------------------------------------------------------ 4.4 diagramas funcionais
def tx(ax, x, y, t, desc=None):
    ax.add_patch(Circle((x, y), .38, fc="white", ec=INK, lw=1.3, zorder=5))
    label(ax, x, y, t, ha="center", va="center", fontsize=8, zorder=6)
    if desc:
        label(ax, x + .5, y, desc, va="center", fontsize=7.5)


def pid_block(ax, x, y, desc=None):
    w, h = 1.2, 1.0
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec=INK, lw=1.3, zorder=5))
    ax.plot([x - w / 2, x + w / 2], [y, y], color=INK, lw=1.1, zorder=6)
    for xx in (x - w / 6, x + w / 6):
        ax.plot([xx, xx], [y - h / 2, y], color=INK, lw=1.1, zorder=6)
    ax.add_patch(Polygon([(x - .17, y + .1), (x + .17, y + .1), (x, y + .38)], closed=True, fc="white", ec=INK,
                         lw=1.1, zorder=6))
    for k, t in enumerate("PID"):
        label(ax, x - w / 3 + k * w / 3, y - h / 4, t, ha="center", va="center", fontsize=7.5, zorder=7)
    if desc:
        label(ax, x + w / 2 + .15, y, desc, va="center", fontsize=7.5)


def fcv(ax, x, y, desc="Válvula de controle"):
    ax.add_patch(Polygon([(x - .45, y + .2), (x + .45, y + .2), (x + .32, y - .2), (x - .32, y - .2)], closed=True,
                         fc="white", ec=INK, lw=1.2, zorder=5))
    label(ax, x, y, "FCV", ha="center", va="center", fontsize=7, zorder=6)
    label(ax, x + .6, y, desc, va="center", fontsize=7.5)


def manual(ax, x, y, t, s=.3):
    ax.add_patch(Polygon([(x - s, y), (x, y + s), (x + s, y), (x, y - s)], closed=True, fc="white", ec=INK, lw=1.2,
                         zorder=5))
    label(ax, x, y, t, ha="center", va="center", fontsize=7, zorder=6)


def arr(ax, pts, dashed=False):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=INK, lw=1.2, ls="--" if dashed else "-", zorder=3)
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    ax.annotate("", xy=(x1, y1), xytext=(x0 + .8 * (x1 - x0), y0 + .8 * (y1 - y0)),
                arrowprops=dict(arrowstyle="-|>,head_width=0.15,head_length=0.3", color=INK, lw=1.2), zorder=4)


def fig_funcionais():
    fig, axs = plt.subplots(1, 3, figsize=(11, 4.4), gridspec_kw=dict(width_ratios=[1, 1.35, 1.1]))
    for a in axs:
        a.set_aspect("equal"); a.axis("off")
    # (a) malha simples
    ax = axs[0]; ax.set_xlim(-1, 3.4); ax.set_ylim(-.6, 5.2)
    tx(ax, 0, 4.4, "FT", "Transmissor\nde vazão")
    pid_block(ax, 0, 2.4, "Controlador\nPID")
    fcv(ax, 0, .4)
    arr(ax, [(0, 4.02), (0, 2.9)]); arr(ax, [(0, 1.9), (0, .6)])
    ax.set_title("(a) malha simples", fontsize=9)
    # (b) cascata
    ax = axs[1]; ax.set_xlim(-1, 4.6); ax.set_ylim(-.6, 5.2)
    tx(ax, 0, 4.4, "LT", "Nível")
    tx(ax, 2.4, 4.4, "FT", "Vazão")
    pid_block(ax, 0, 2.4, None)
    pid_block(ax, 2.4, 2.4, "secundário")
    label(ax, -.7, 1.75, "primário", ha="right", va="top", fontsize=7.5)
    fcv(ax, 2.4, .4, "")
    arr(ax, [(0, 4.02), (0, 2.9)]); arr(ax, [(2.4, 4.02), (2.4, 2.9)])
    arr(ax, [(0, 1.9), (0, 1.2), (1.2, 1.2), (1.2, 2.6), (1.8, 2.6)])
    arr(ax, [(2.4, 1.9), (2.4, .6)])
    ax.set_title("(b) controle em cascata", fontsize=9)
    # (c) auto/manual com rastreamento de set-point
    ax = axs[2]; ax.set_xlim(-2.4, 3.2); ax.set_ylim(-.6, 5.2)
    tx(ax, 0, 4.4, "FT", "Transmissor")
    pid_block(ax, 0, 2.6, "PID")
    rect = Rectangle((-1.55, 2.8), .7, .4, fc="white", ec=INK, lw=1.2, zorder=5)
    ax.add_patch(rect); label(ax, -1.2, 3.0, "T", ha="center", va="center", fontsize=7, zorder=6)
    manual(ax, -2.05, 3.0, "A")
    manual(ax, 0, 1.2, "T"); manual(ax, .7, 1.2, "A")
    fcv(ax, 0, 0.0, "")
    arr(ax, [(0, 4.02), (0, 3.1)])
    arr(ax, [(0, 3.75), (-1.2, 3.75), (-1.2, 3.2)])
    arr(ax, [(-.85, 3.0), (-.6, 3.0)])
    arr(ax, [(-1.75, 3.0), (-1.55, 3.0)])
    ax.plot([.3, .4], [1.2, 1.2], color=INK, lw=1.2)
    arr(ax, [(0, 2.1), (0, 1.5)]); arr(ax, [(0, .9), (0, .2)])
    arr(ax, [(-.3, 1.2), (-1.2, 1.2), (-1.2, 2.8)], dashed=True)
    ax.set_title("(c) auto/manual e rastreamento", fontsize=9)
    fig.tight_layout()
    save(fig, "cap04_fig7_5_diagramas_funcionais")


# ------------------------------------------------------------------ 4.5 símbolos
def fig_linhas():
    fig, ax = new(8, 3.8, (-0.2, 12.2), (-0.4, 5.6))
    items = []

    def cell(i, j, title):
        x0, y = 3.1 * j, 4.6 - 1.7 * i
        label(ax, x0 + 1.2, y + .35, title, ha="center", va="bottom", fontsize=7.5)
        return x0, y
    # linha de processo
    x, y = cell(0, 0, "Processo"); ax.plot([x, x + 2.4], [y, y], color=INK, lw=2.2)
    x, y = cell(0, 1, "Suprimento / tomada\nde impulso"); ax.plot([x, x + 2.4], [y, y], color=INK, lw=1.0)
    x, y = cell(0, 2, "Sinal elétrico"); signal(ax, [(x, y), (x + 2.4, y)])
    x, y = cell(0, 3, "Sinal pneumático"); pneumatic(ax, [(x, y), (x + 2.4, y)])
    x, y = cell(1, 0, "Sinal hidráulico"); ax.plot([x, x + 2.4], [y, y], color=INK, lw=1.0)
    for xx in (x + .8, x + 1.6):
        ax.plot([xx, xx, xx + .15], [y + .15, y - .15, y - .15], color=INK, lw=1.0)
    x, y = cell(1, 1, "Tubo capilar"); ax.plot([x, x + 2.4], [y, y], color=INK, lw=1.0)
    for xx in (x + .8, x + 1.6):
        ax.plot([xx - .12, xx + .12], [y - .12, y + .12], color=INK, lw=1.0)
        ax.plot([xx - .12, xx + .12], [y + .12, y - .12], color=INK, lw=1.0)
    x, y = cell(1, 2, "Rede de campo\n(fieldbus)"); ax.plot([x, x + 2.4], [y, y], color=INK, lw=1.0)
    for xx in (x + .8, x + 1.6):
        ax.add_patch(Circle((xx, y), .09, fc="white", ec=INK, lw=1.0, zorder=3))
    x, y = cell(1, 3, "Ligação de dados\n(sistema comum)"); ax.plot([x, x + 2.4], [y, y], color=INK, lw=1.0,
                                                                   ls=(0, (1, 2)))
    for xx in (x + .8, x + 1.6):
        ax.add_patch(Circle((xx, y), .09, fc="white", ec=INK, lw=1.0, zorder=3))
    x, y = cell(2, 0, "Ligação mecânica"); ax.plot([x, x + 2.4], [y, y], color=INK, lw=1.0)
    for xx in (x + .8, x + 1.6):
        ax.add_patch(Circle((xx, y), .1, fc=INK, ec=INK, zorder=3))
    x, y = cell(2, 1, "Rádio"); ax.text(x + 1.2, y, "∿   ∿   ∿", ha="center", va="center", fontsize=13)
    x, y = cell(2, 2, "Guia de onda / sônico"); ax.text(x + 1.2, y, "~ ~ ~", ha="center", va="center", fontsize=13)
    x, y = cell(2, 3, "Indefinido"); ax.plot([x, x + 2.4], [y, y], color=INK, lw=1.0)
    for xx in (x + .8, x + 1.6):
        ax.plot([xx - .1, xx + .1], [y - .15, y + .15], color=INK, lw=1.0)
    save(fig, "cap04_fig7_6_linhas")


def fig_valvulas():
    fig, ax = new(9, 6.0, (-0.6, 14.2), (-3.2, 6.4))
    # corpos
    label(ax, -.5, 6.1, "Tipos de corpo", fontsize=9, weight="bold")
    kinds = [("genérica", "Genérica"), ("globo", "Globo"), ("gaveta", "Gaveta"), ("esfera", "Esfera"),
             ("borboleta", "Borboleta")]
    for k, (kind, t) in enumerate(kinds):
        x = 1.0 + 2.8 * k
        ax.plot([x - .7, x + .7], [5.0, 5.0], color=INK, lw=1.3, zorder=1)
        body(ax, x, 5.0, kind=kind)
        label(ax, x, 5.5, t, ha="center", fontsize=8)
    # retenção, alívio, 3 vias, angular
    x = 1.0
    ax.plot([x - .7, x + .7], [3.4, 3.4], color=INK, lw=1.3)
    ax.add_patch(Polygon([(x - .25, 3.55), (x - .25, 3.25), (x + .25, 3.4)], closed=True, fc="white", ec=INK, lw=1.3,
                         zorder=5))
    ax.plot([x + .25, x + .25], [3.2, 3.6], color=INK, lw=1.4, zorder=5)
    label(ax, x, 3.85, "Retenção", ha="center", fontsize=8)
    x = 3.8   # três vias
    ax.plot([x - .7, x + .7], [3.4, 3.4], color=INK, lw=1.3)
    ax.plot([x, x], [3.4, 2.7], color=INK, lw=1.3)
    body(ax, x, 3.4)
    ax.add_patch(Polygon([(x - .15, 3.15), (x + .15, 3.15), (x, 3.4)], closed=True, fc="white", ec=INK, lw=1.3,
                         zorder=6))
    label(ax, x, 3.85, "Três vias", ha="center", fontsize=8)
    x = 6.6   # angular
    ax.plot([x - .7, x - .25], [3.4, 3.4], color=INK, lw=1.3)
    ax.plot([x, x], [3.15, 2.7], color=INK, lw=1.3)
    ax.add_patch(Polygon([(x - .25, 3.55), (x - .25, 3.25), (x, 3.4)], closed=True, fc="white", ec=INK, lw=1.3,
                         zorder=5))
    ax.add_patch(Polygon([(x - .15, 3.15), (x + .15, 3.15), (x, 3.4)], closed=True, fc="white", ec=INK, lw=1.3,
                         zorder=5))
    label(ax, x, 3.85, "Angular", ha="center", fontsize=8)
    x = 9.4   # alívio
    ax.plot([x, x], [2.7, 3.15], color=INK, lw=1.3)
    ax.plot([x, x + .7], [3.4, 3.4], color=INK, lw=1.3)
    ax.add_patch(Polygon([(x - .15, 3.15), (x + .15, 3.15), (x, 3.4)], closed=True, fc="white", ec=INK, lw=1.3,
                         zorder=5))
    ax.add_patch(Polygon([(x + .25, 3.55), (x + .25, 3.25), (x, 3.4)], closed=True, fc="white", ec=INK, lw=1.3,
                         zorder=5))
    xs = [x - .12, x + .12] * 3
    ax.plot([x] + [x + (.12 if i % 2 else -.12) for i in range(5)] + [x], [3.4 + .1 * i for i in range(7)],
            color=INK, lw=1.0, zorder=5)
    label(ax, x, 4.15, "Alívio / segurança", ha="center", fontsize=8)
    x = 12.2  # status fechada
    ax.plot([x - .7, x + .7], [3.4, 3.4], color=INK, lw=1.3)
    body(ax, x, 3.4, kind="genérica", fill=INK)
    label(ax, x, 3.85, "Fechada (status)", ha="center", fontsize=8)
    # atuadores
    label(ax, -.5, 1.9, "Atuadores e modo de falha", fontsize=9, weight="bold")

    def base(x, y=0):
        ax.plot([x - .7, x + .7], [y, y], color=INK, lw=1.3, zorder=1)
        body(ax, x, y)
    act = [("Diafragma", "diaf"), ("Motor elétrico", "M"), ("Solenoide", "S"), ("Pistão", "pistao"),
           ("Manual", "manual")]
    for k, (t, a) in enumerate(act):
        x = 1.0 + 2.8 * k
        base(x)
        if a == "diaf":
            diaphragm(ax, x, 0)
        elif a in ("M", "S"):
            ax.plot([x, x], [0, .45], color=INK, lw=1.3)
            if a == "M":
                ax.add_patch(Circle((x, .7), .25, fc="white", ec=INK, lw=1.3, zorder=5))
            else:
                ax.add_patch(Rectangle((x - .25, .45), .5, .5, fc="white", ec=INK, lw=1.3, zorder=5))
            label(ax, x, .7, a, ha="center", va="center", fontsize=8, zorder=6)
        elif a == "pistao":
            ax.plot([x, x], [0, .45], color=INK, lw=1.3)
            ax.add_patch(Rectangle((x - .3, .45), .6, .55, fc="white", ec=INK, lw=1.3, zorder=5))
            ax.plot([x - .3, x + .3], [.7, .7], color=INK, lw=1.1, zorder=6)
        else:
            ax.plot([x, x], [0, .5], color=INK, lw=1.3)
            ax.plot([x - .25, x + .25], [.5, .5], color=INK, lw=1.6)
        label(ax, x, 1.25, t, ha="center", fontsize=8)
    for k, (t, d) in enumerate((("Falha aberta (FO)", 1), ("Falha fechada (FC)", -1), ("Falha travada (FL)", 0))):
        x = 2.4 + 4.0 * k
        base(x, -2.2)
        diaphragm(ax, x, -2.2)
        if d:
            lo, hi = (-2.05, -1.35) if d > 0 else (-1.35, -2.05)
            ax.annotate("", xy=(x + .55, hi), xytext=(x + .55, lo),
                        arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2))
        else:
            for dy in (-.12, .12):
                ax.plot([x + .4, x + .7], [-1.9 + dy, -1.9 + dy], color=INK, lw=1.2)
        label(ax, x, -2.85, t, ha="center", va="top", fontsize=8)
    save(fig, "cap04_fig7_7_valvulas")


if __name__ == "__main__":
    fig_pfd(); fig_pid(); fig_baloes(); fig_malha(); fig_funcionais(); fig_linhas(); fig_valvulas()
    print(sorted(f for f in os.listdir(OUT) if f.startswith("cap04")))
