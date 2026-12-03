"""Figuras do capítulo 3 (Stephanopoulos, 1984, cap. 2), redesenhadas.

P&IDs no padrão ISA-5.1 e diagramas de blocos das configurações de controle.
Uso:  python gerar_figuras_cap03.py <pasta_de_saida>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_figuras import INK, LW, WATER, agitator, bubble, label, line, new, signal, valve  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)
STEAM, CW = "#b05a1e", "#2a7a4a"


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ------------------------------------------------------------------ primitivas
def column(ax, x, y0, w, h):
    ax.add_patch(FancyBboxPatch((x - w / 2, y0), w, h, boxstyle=f"round,pad=0,rounding_size={w / 2}",
                                fc="#eef3f8", ec=INK, lw=LW, zorder=3))


def hx(ax, x, y, r=0.3):
    """Trocador de calor genérico (círculo atravessado por uma linha em zigue-zague)."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=1.5, zorder=5))
    ax.plot([x - r * 1.2, x - r * .3, x + r * .3, x + r * 1.2], [y - r * 1.2, y + r * .2, y - r * .2, y + r * 1.2],
            color=INK, lw=1.2, zorder=6)


def box(ax, x, y, w, h, text, fs=8, fc="white"):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.03,rounding_size=0.1",
                                fc=fc, ec=INK, lw=1.3, zorder=5))
    label(ax, x, y, text, ha="center", va="center", fontsize=fs, zorder=6)


def column_base(ax, xc=4.0, y0=0.6, h=5.0, w=1.1, feed_y=3.0):
    """Coluna com condensador de topo, refluxo com válvula de controle e refervedor."""
    column(ax, xc, y0, w, h)
    top, bot = y0 + h, y0
    # vapor de topo -> condensador -> divisão refluxo/destilado
    cx, cy = xc + 2.4, top + .9
    line(ax, [(xc, top), (xc, top + .9), (cx - .3, cy)], arrow=False)
    hx(ax, cx, cy)
    label(ax, cx + .45, cy + .35, "água de\nresfriamento", fontsize=7, color=CW)
    sy = top - .6
    ax.plot([cx, cx], [cy - .3, sy], color=INK, lw=LW, zorder=2)
    line(ax, [(cx, sy), (cx + 2.6, sy)])
    label(ax, cx + 2.6, sy + .1, "destilado", fontsize=8, ha="right", va="bottom")
    line(ax, [(cx, sy), (xc + w / 2, sy)])
    vtop = valve(ax, xc + 1.3, sy, tag=None)
    label(ax, xc + 1.3, sy - .35, "refluxo", fontsize=7, ha="center", va="top")
    # alimentação
    line(ax, [(xc - 3.0, feed_y), (xc - w / 2, feed_y)])
    label(ax, xc - 3.0, feed_y + .1, "alimentação", fontsize=8, va="bottom")
    # refervedor e produto de fundo
    rx, ry = xc + 1.6, bot + .2
    line(ax, [(xc, bot), (xc, bot - .6), (xc + 4.4, bot - .6)])
    label(ax, xc + 4.4, bot - .5, "produto de fundo", fontsize=8, ha="right", va="bottom")
    ax.plot([xc + 1.6, xc + 1.6], [bot - .6, ry - .3], color=INK, lw=1.4)
    hx(ax, rx, ry)
    line(ax, [(rx, ry + .3), (rx, ry + .7), (xc + w / 2, ry + .7)])
    label(ax, rx + .4, ry, "vapor", fontsize=7, color=STEAM, va="center")
    return dict(xc=xc, top=top, bot=bot, w=w, sy=sy, cx=cx, vtop=vtop, feed_y=feed_y)


def fig_2_2a():
    fig, ax = new(7.5, 5.2, (0.6, 11.0), (-0.4, 7.2))
    g = column_base(ax)
    # analisador no destilado
    ax.plot([g["cx"] + 1.5, g["cx"] + 1.5], [g["sy"], g["sy"] - .55], color=INK, lw=1.2)
    bubble(ax, g["cx"] + 1.5, g["sy"] - .9, "AT", "1")
    bubble(ax, g["cx"] + 1.5, g["sy"] - 2.2, "AC", "1", board=True)
    signal(ax, [(g["cx"] + 1.5, g["sy"] - 1.26), (g["cx"] + 1.5, g["sy"] - 1.84)])
    signal(ax, [(g["cx"] + 1.14, g["sy"] - 2.2), (g["vtop"][0], g["sy"] - 2.2), g["vtop"]])
    ax.annotate("set-point", xy=(g["cx"] + 1.86, g["sy"] - 2.2), xytext=(g["cx"] + 2.3, g["sy"] - 2.9), fontsize=8,
                arrowprops=dict(arrowstyle="->", lw=1))
    save(fig, "cap03_fig2_2a_coluna_realimentacao")


def fig_2_2b():
    fig, ax = new(7.5, 5.2, (0.6, 11.0), (-0.4, 7.2))
    g = column_base(ax)
    ax.plot([2.6, 2.6], [g["feed_y"], g["feed_y"] + .5], color=INK, lw=1.2)
    bubble(ax, 2.6, g["feed_y"] + .86, "AT", "2")
    bubble(ax, 2.6, g["feed_y"] + 2.6, "AC", "2", board=True)
    signal(ax, [(2.6, g["feed_y"] + 1.22), (2.6, g["feed_y"] + 2.24)])
    signal(ax, [(2.6, g["feed_y"] + 2.96), (2.6, 7.0), (g["vtop"][0], 7.0), g["vtop"]])
    label(ax, 2.1, g["feed_y"] + 2.6, "antealim.", fontsize=7, ha="right", va="center")
    save(fig, "cap03_fig2_2b_coluna_antealimentacao")


def fig_2_2c():
    fig, ax = new(7.5, 5.2, (-0.6, 11.0), (-0.4, 7.2))
    g = column_base(ax, feed_y=2.0)
    ys = [4.6, 3.8, 3.0]
    for i, y in enumerate(ys, 1):
        bubble(ax, 2.5, y, "TT", str(i), r=.3)
        signal(ax, [(2.8, y), (g["xc"] - g["w"] / 2, y)])
        signal(ax, [(2.2, y), (1.6, y)])
    box(ax, 0.6, 3.8, 1.9, 1.9, "AY-3\nestimador:\ncalcula $x_D$\na partir de\n$T_1, T_2, T_3$", fs=7)
    bubble(ax, 0.6, 5.8, "AC", "3", board=True)
    signal(ax, [(0.6, 4.75), (0.6, 5.44)])
    signal(ax, [(0.6, 6.16), (0.6, 7.0), (g["vtop"][0], 7.0), g["vtop"]])
    save(fig, "cap03_fig2_2c_coluna_inferencial")


# ------------------------------------------------------------------ diagramas de blocos
def arrow(ax, p0, p1, dashed=False, lw=1.3):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=11, color=INK, lw=lw,
                                 ls=(0, (4, 3)) if dashed else "-", zorder=3))


def process_block(ax, x=4, y=3, w=2.4, h=1.6, text="Processo"):
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="#eef3f8", ec=INK, lw=1.6, zorder=4))
    label(ax, x, y, text, ha="center", va="center", fontsize=10, zorder=5)
    for k in range(3):                        # entradas manipuladas
        yy = y + .5 - .5 * k
        arrow(ax, (x - w / 2 - 1.5, yy), (x - w / 2, yy))
        arrow(ax, (x + w / 2, yy), (x + w / 2 + 1.8, yy))
    for k in range(3):                        # perturbações e saídas não medidas
        xx = x - .5 + .5 * k
        arrow(ax, (xx, y + h / 2 + 1.0), (xx, y + h / 2))
        arrow(ax, (xx, y - h / 2), (xx, y - h / 2 - 1.0))


def fig_2_1():
    fig, ax = new(7.6, 4.4, (-1.4, 8.6), (0.3, 5.9))
    process_block(ax, text="Sistema de\nprocessamento")
    label(ax, 4, 5.0, "perturbações externas\nmedidas ($d$)   e   não medidas ($d'$)", ha="center", va="bottom", fontsize=9)
    label(ax, 1.15, 3, "variáveis\nmanipuladas\n($m$)", ha="right", va="center", fontsize=9)
    label(ax, 7.6, 3, "saídas\nmedidas\n($y$)", ha="center", va="center", fontsize=9)
    label(ax, 4, 1.0, "saídas não medidas ($z$)", ha="center", va="top", fontsize=9)
    save(fig, "cap03_fig2_1_variaveis")


def fig_2_345(kind):
    fig, ax = new(7.6, 5.2, (-1.4, 8.8), (-2.0, 5.9))
    process_block(ax)
    if kind == "antealimentacao":
        label(ax, 4.75, 4.4, "perturbações", ha="left", va="center", fontsize=9)
    else:
        label(ax, 4, 5.0, "perturbações", ha="center", va="bottom", fontsize=9)
    label(ax, 1.15, 3, "variáveis\nmanipuladas", ha="right", va="center", fontsize=9)
    label(ax, 7.9, 3, "saídas\nmedidas", ha="center", va="center", fontsize=9)
    label(ax, 4, 1.05, "saídas não medidas", ha="center", va="top", fontsize=8)
    if kind == "realimentacao":
        box(ax, 4, -0.6, 2.2, .8, "Controlador", fs=9)
        signal(ax, [(6.6, 3.5), (6.6, -0.6), (5.1, -0.6)], arrow=True)
        signal(ax, [(2.9, -0.6), (1.6, -0.6), (1.6, 3.5)], arrow=True)
        signal(ax, [(4.0, -1.8), (4.0, -1.0)], arrow=True)
        label(ax, 4.15, -1.7, "set-points", ha="left", va="center", fontsize=8)
        name, title = "cap03_fig2_3_estrutura_realimentacao", None
    elif kind == "inferencial":
        box(ax, 2.6, -0.6, 2.0, .8, "Controlador", fs=9)
        box(ax, 6.2, -0.6, 2.4, 1.0, "Estimador:\nestima as variáveis\ncontroladas não medidas", fs=7)
        signal(ax, [(6.6, 3.5), (6.6, -0.1)], arrow=True)
        signal(ax, [(5.0, -0.6), (3.6, -0.6)], arrow=True)
        signal(ax, [(1.6, -0.6), (1.6, 3.5)], arrow=True)
        signal(ax, [(2.6, -1.8), (2.6, -1.0)], arrow=True)
        label(ax, 2.75, -1.7, "set-points", ha="left", va="center", fontsize=8)
        name = "cap03_fig2_4_estrutura_inferencial"
    else:
        box(ax, 1.6, 5.4, 2.0, .8, "Controlador", fs=9)
        signal(ax, [(3.5, 4.5), (3.05, 4.5), (3.05, 5.4), (2.6, 5.4)], arrow=True)
        signal(ax, [(1.6, 5.0), (1.6, 3.5)], arrow=True)
        name = "cap03_fig2_5_estrutura_antealimentacao"
    save(fig, name)


# ------------------------------------------------------------------ planta do exemplo 2.13
def fig_2_9():
    fig, ax = new(9, 5.6, (-0.4, 13.6), (-1.2, 7.2))
    # CSTR com camisa
    x0, y0, w, h, lv = 1.2, 1.2, 2.6, 3.0, 2.3
    ax.add_patch(Rectangle((x0, y0), w, lv, fc=WATER, ec="none", zorder=1))
    ax.plot([x0, x0, x0 + w, x0 + w, x0], [y0 + h, y0, y0, y0 + h, y0 + h], color=INK, lw=LW, zorder=3)
    g = .22
    ax.plot([x0 - g, x0 - g, x0 + w + g, x0 + w + g], [y0 + lv, y0 - g, y0 - g, y0 + lv], color=INK, lw=1.4, zorder=3)
    agitator(ax, x0 + w * .5, y0 + h + .25, y0 + .9)
    label(ax, x0 + w / 2, y0 + .35, r"A + B $\rightarrow$ C", ha="center", fontsize=9)
    label(ax, x0 + w / 2 - .15, y0 - .45, "CSTR com camisa", ha="right", va="top", fontsize=8)
    line(ax, [(0.0, 6.2), (x0 + .6, 6.2), (x0 + .6, y0 + h)])
    label(ax, 0.0, 6.3, r"A: $F_A$, $T_A$", fontsize=8, va="bottom")
    line(ax, [(0.0, 5.5), (x0 + 1.0, 5.5), (x0 + 1.0, y0 + h)])
    label(ax, 0.0, 5.6, r"B: $F_B$, $T_B$", fontsize=8, va="bottom")
    line(ax, [(-0.3, y0 + .4), (x0 - g, y0 + .4)], color=STEAM, lw=1.6)
    label(ax, -0.3, y0 + .5, "vapor", fontsize=7, color=STEAM, va="bottom")
    line(ax, [(x0 + w + g, y0 + lv * .9), (x0 + w + 1.2, y0 + lv * .9)], color=STEAM, lw=1.6)
    label(ax, x0 + w + 1.25, y0 + lv * .9, "condensado", fontsize=7, va="center")
    # bomba
    px, py = x0 + w / 2 + 1.0, -0.2
    ax.plot([x0 + w / 2, x0 + w / 2, px - .35], [y0 - g, py, py], color=INK, lw=LW)
    ax.add_patch(Circle((px, py), .35, fc="white", ec=INK, lw=1.5, zorder=5))
    ax.plot([px - .2, px + .35], [py + .28, py + .02], color=INK, lw=1.2, zorder=6)
    # coluna
    xc = 8.0
    column(ax, xc, 0.6, 1.1, 5.2)
    line(ax, [(px + .35, py), (6.6, py), (6.6, 3.0), (xc - .55, 3.0)])
    label(ax, 5.2, py + .1, "A + B + C", fontsize=8, va="bottom")
    label(ax, xc - .75, 5.2, "coluna de\ndestilação", ha="right", va="center", fontsize=8)
    # topo: condensador, tambor, reciclo de A + B
    cx, cy = xc + 2.2, 6.4
    line(ax, [(xc, 5.8), (xc, 6.4), (cx - .3, cy)], arrow=False)
    hx(ax, cx, cy)
    ax.add_patch(FancyBboxPatch((cx - .9, 4.7), 1.8, .6, boxstyle="round,pad=0,rounding_size=.3",
                                fc="#eef3f8", ec=INK, lw=1.4, zorder=4))
    ax.plot([cx, cx], [cy - .3, 5.3], color=INK, lw=LW)
    line(ax, [(cx - .9, 5.0), (xc + .55, 5.0)])
    ax.plot([cx, cx], [4.7, 4.1], color=INK, lw=LW)
    line(ax, [(cx, 4.1), (12.8, 4.1), (12.8, 7.0), (x0 + 1.4, 7.0), (x0 + 1.4, y0 + h)])
    label(ax, 12.7, 4.2, r"$F_D$: A + B (reciclo)", fontsize=8, ha="right", va="bottom")
    # fundo
    line(ax, [(xc, 0.6), (xc, -0.9)])
    label(ax, xc + .15, -0.8, r"$F_P$: C", fontsize=8)
    hx(ax, xc + 1.6, 0.8)
    line(ax, [(xc + 1.6, 1.1), (xc + 1.6, 1.5), (xc + .55, 1.5)])
    ax.plot([xc, xc + 1.6, xc + 1.6], [0.1, 0.1, 0.5], color=INK, lw=1.4)
    label(ax, xc + 2.0, 0.8, "vapor", fontsize=7, color=STEAM, va="center")
    save(fig, "cap03_fig2_9_planta")


if __name__ == "__main__":
    fig_2_1(); fig_2_2a(); fig_2_2b(); fig_2_2c()
    fig_2_345("realimentacao"); fig_2_345("inferencial"); fig_2_345("antealimentacao"); fig_2_9()
    print(sorted(f for f in os.listdir(OUT) if f.startswith("cap03")))
