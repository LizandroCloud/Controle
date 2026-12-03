"""Figuras estilo P&ID (ISA-5.1) do capítulo 2 (Smith & Corripio, cap. 1), redesenhadas.

Uso:  python gerar_figuras_cap02.py <pasta_de_saida>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_figuras import INK, LW, bubble, label, line, new, signal, valve  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)
STEAM = "#b05a1e"


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def pneumatic(ax, pts):
    """Sinal pneumático (ISA-5.1): linha cheia com traços duplos."""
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
            ax.plot([cx + .12 * (px + ux), cx - .12 * (px + ux)], [cy + .12 * (py + uy), cy - .12 * (py + uy)],
                    color=INK, lw=1.1)


def exchanger(ax, x0=2.0, y0=1.0, w=5.0, h=1.0):
    """Trocador casco e tubo horizontal; vapor no casco, fluido de processo nos tubos."""
    ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=0.45",
                                fc="#eef3f8", ec=INK, lw=LW, zorder=3))
    for xx in (x0 + .55, x0 + w - .55):
        ax.plot([xx, xx], [y0, y0 + h], color=INK, lw=1.2, zorder=4)
    yc = y0 + h / 2
    # corrente de processo
    line(ax, [(0.0, yc), (x0, yc)])
    line(ax, [(x0 + w, yc), (x0 + w + 2.4, yc)])
    # vapor entra por cima, condensado sai por baixo pelo purgador
    sx = x0 + w - 1.3
    line(ax, [(sx, y0 + h + 1.6), (sx, y0 + h)], color=STEAM, lw=1.6)
    cx = x0 + 1.5
    ax.plot([cx, cx], [y0, y0 - .55], color=STEAM, lw=1.6, zorder=2)
    ax.add_patch(Rectangle((cx - .2, y0 - .95), .4, .4, fc="white", ec=INK, lw=1.2, zorder=4))
    label(ax, cx, y0 - .75, "T", ha="center", va="center", fontsize=8, weight="bold", zorder=6)
    line(ax, [(cx, y0 - .95), (cx, y0 - 1.6)], color=STEAM, lw=1.6)
    label(ax, cx + .3, y0 - 1.35, "condensado", fontsize=8, va="center")
    label(ax, cx + .3, y0 - .75, "purgador", fontsize=8, va="center")
    label(ax, 0.0, yc - .15, "corrente de processo\n" + r"$T_i(t)$, $q(t)$", fontsize=9, va="top")
    label(ax, x0 + w + 2.4, yc - .15, r"$T(t)$", fontsize=10, ha="right", va="top")
    return dict(x0=x0, y0=y0, w=w, h=h, yc=yc, sx=sx, sy=y0 + h + 1.0)


def fig_1_1():
    fig, ax = new(7, 4.0, (-0.3, 9.6), (-1.4, 4.2))
    g = exchanger(ax)
    valve(ax, g["sx"], g["sy"], actuator=False, vertical=True, tag="HV", tag_side="left")
    label(ax, g["sx"] + .2, g["sy"] + .6, "vapor", fontsize=9)
    save(fig, "cap02_fig1_1_trocador")


def fig_1_2():
    fig, ax = new(7.5, 4.6, (-0.3, 9.9), (-1.4, 4.9))
    g = exchanger(ax)
    top = valve(ax, g["sx"], g["sy"], vertical=True, tag="TV-22", tag_side="right")
    label(ax, g["sx"] + .2, g["sy"] + .6, "vapor", fontsize=9)
    tx = g["x0"] + g["w"] + 1.0
    ax.plot([tx, tx], [g["yc"], g["yc"] + .5], color=INK, lw=1.2)
    bubble(ax, tx, g["yc"] + .86, "TT", "22")
    bubble(ax, tx, 3.9, "TC", "22", board=True)
    signal(ax, [(tx, g["yc"] + 1.22), (tx, 3.54)])
    signal(ax, [(tx - .36, 3.9), (top[0] - .3, 3.9), (top[0] - .3, top[1]), top])
    label(ax, tx + .45, g["yc"] + .5, "sensor e\ntransmissor", fontsize=8, va="center")
    label(ax, tx + .45, 3.9, "controlador", fontsize=8, va="center")
    label(ax, g["sx"] - 1.2, g["sy"] - .55, "elemento final\nde controle", fontsize=8, ha="right", va="center")
    save(fig, "cap02_fig1_2_realimentacao")


def fig_1_3():
    fig, ax = new(6, 1.6, (0, 7.4), (-0.8, 1.0))
    signal(ax, [(0.2, 0), (3.34, 0)])
    bubble(ax, 3.7, 0, "FY", "10")
    label(ax, 4.15, .3, "I/P", fontsize=9, weight="bold")
    pneumatic(ax, [(4.06, 0), (7.2, 0)])
    label(ax, 1.7, -.3, "elétrico: 4–20 mA", ha="center", va="top", fontsize=9)
    label(ax, 5.6, -.3, "pneumático: 3–15 psig", ha="center", va="top", fontsize=9)
    save(fig, "cap02_fig1_3_transdutor_ip")


def ff_base(ax, with_fb):
    g = exchanger(ax, x0=2.6)
    top = valve(ax, g["sx"], g["sy"], vertical=True, tag="TV", tag_side="right")
    label(ax, g["sx"] + .2, g["sy"] + .6, "vapor", fontsize=9)
    # medições das perturbações na entrada
    fx, tx = 0.6, 1.7
    for x, f in ((fx, "FT"), (tx, "TT")):
        ax.plot([x, x], [g["yc"], g["yc"] + .5], color=INK, lw=1.2)
        bubble(ax, x, g["yc"] + .86, f, "11")
    # controlador por antealimentação (bloco de cálculo)
    bx, by = 0.3, 3.6
    ax.add_patch(FancyBboxPatch((bx, by), 2.2, .8, boxstyle="round,pad=0.03,rounding_size=0.1",
                                fc="white", ec=INK, lw=1.3, zorder=5))
    label(ax, bx + 1.1, by + .4, "controlador por\nantealimentação", ha="center", va="center", fontsize=8, zorder=6)
    signal(ax, [(fx, g["yc"] + 1.22), (fx, by)])
    signal(ax, [(tx, g["yc"] + 1.22), (tx, by)])
    # I/P e válvula
    iy = by + .4
    bubble(ax, g["sx"] - .9, iy + .9, "FY", "11")
    signal(ax, [(bx + 2.2, iy), (g["sx"] - .9, iy), (g["sx"] - .9, iy + .54)])
    pneumatic(ax, [(g["sx"] - .54, iy + .9), (top[0] - .25, iy + .9), (top[0] - .25, top[1]), top])
    label(ax, g["sx"] - .4, iy + 1.35, "I/P", fontsize=8, weight="bold")
    if with_fb:
        ox = g["x0"] + g["w"] + 1.3
        ax.plot([ox, ox], [g["yc"], g["yc"] + .5], color=INK, lw=1.2)
        bubble(ax, ox, g["yc"] + .86, "TT", "10")
        bubble(ax, 3.6, 5.9, "TIC", "10", board=True)
        signal(ax, [(ox, g["yc"] + 1.22), (ox, 5.9), (3.96, 5.9)])
        signal(ax, [(3.24, 5.9), (1.4, 5.9), (1.4, by + .8)], arrow=True)
        label(ax, 3.6, 6.35, "compensação por realimentação", ha="center", va="bottom", fontsize=7.5)
    return g


def fig_1_5():
    fig, ax = new(7.8, 5.0, (-0.3, 10.4), (-1.4, 6.0))
    ff_base(ax, with_fb=False)
    save(fig, "cap02_fig1_5_antealimentacao")


def fig_1_6():
    fig, ax = new(7.8, 5.6, (-0.3, 10.4), (-1.4, 6.8))
    ff_base(ax, with_fb=True)
    save(fig, "cap02_fig1_6_antealimentacao_realimentacao")


if __name__ == "__main__":
    fig_1_1(); fig_1_2(); fig_1_3(); fig_1_5(); fig_1_6()
    print(sorted(f for f in os.listdir(OUT) if f.startswith("cap02")))
