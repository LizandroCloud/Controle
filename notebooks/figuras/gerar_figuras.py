"""Figuras estilo P&ID (ISA-5.1) do capítulo 1 (Stephanopoulos, 1984), redesenhadas.

Uso:  python gerar_figuras.py <pasta_de_saida>
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle, Ellipse, Polygon, Rectangle

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)
INK, WATER, BLUE = "#1a1a1a", "#d6e7f7", "#3c78b4"
LW, SIG = 2.0, 1.2


# ------------------------------------------------------------------ primitivas
def new(w, h, xlim, ylim):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    return fig, ax


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def line(ax, pts, arrow=True, lw=LW, color=INK):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=lw, solid_capstyle="butt", zorder=2)
    if arrow:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        ax.annotate("", xy=(x1, y1), xytext=(x0 + 0.8 * (x1 - x0), y0 + 0.8 * (y1 - y0)),
                    arrowprops=dict(arrowstyle="-|>,head_width=0.3,head_length=0.6", color=color, lw=lw),
                    zorder=3)


def signal(ax, pts, arrow=False):
    """Sinal elétrico (ISA-5.1): linha tracejada."""
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=INK, lw=SIG, ls=(0, (5, 3)), zorder=2)
    if arrow:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        ax.annotate("", xy=(x1, y1), xytext=(x0 + 0.9 * (x1 - x0), y0 + 0.9 * (y1 - y0)),
                    arrowprops=dict(arrowstyle="-|>,head_width=0.2,head_length=0.4", color=INK, lw=SIG))


def valve(ax, x, y, s=0.28, actuator=True, vertical=False, tag=None, tag_side="below"):
    """Válvula globo; actuator=True desenha o atuador pneumático de diafragma."""
    if vertical:
        t1 = [(x - s * .6, y + s), (x + s * .6, y + s), (x, y)]
        t2 = [(x - s * .6, y - s), (x + s * .6, y - s), (x, y)]
    else:
        t1 = [(x - s, y + s * .6), (x - s, y - s * .6), (x, y)]
        t2 = [(x + s, y + s * .6), (x + s, y - s * .6), (x, y)]
    for t in (t1, t2):
        ax.add_patch(Polygon(t, closed=True, fc="white", ec=INK, lw=1.4, zorder=5))
    top = (x, y)
    if actuator:
        if vertical:   # atuador para a esquerda
            ax.plot([x, x - .5], [y, y], color=INK, lw=1.4, zorder=5)
            ax.add_patch(Arc((x - .5, y), .42, .56, theta1=90, theta2=270, color=INK, lw=1.4, zorder=5))
            ax.plot([x - .5, x - .5], [y - .28, y + .28], color=INK, lw=1.4, zorder=5)
            top = (x - .71, y)
        else:
            ax.plot([x, x], [y, y + .5], color=INK, lw=1.4, zorder=5)
            ax.add_patch(Arc((x, y + .5), .56, .42, theta1=0, theta2=180, color=INK, lw=1.4, zorder=5))
            ax.plot([x - .28, x + .28], [y + .5, y + .5], color=INK, lw=1.4, zorder=5)
            top = (x, y + .71)
    if tag:
        dx, dy, ha, va = {"below": (0, -.4, "center", "top"), "right": (.4, 0, "left", "center"),
                          "left": (-.4, 0, "right", "center"), "above": (0, .85, "center", "bottom")}[tag_side]
        ax.text(x + dx, y + dy, tag, ha=ha, va=va, fontsize=8)
    return top


def bubble(ax, x, y, func, num, board=False, r=0.36):
    """Balão de instrumento: board=True -> instrumento em painel (linha horizontal)."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=1.4, zorder=6))
    if board:
        ax.plot([x - r, x + r], [y, y], color=INK, lw=1.1, zorder=7)
    ax.text(x, y + r * .38, func, ha="center", va="center", fontsize=8.5, weight="bold", zorder=8)
    ax.text(x, y - r * .42, num, ha="center", va="center", fontsize=7.5, zorder=8)


def summing(ax, x, y, r=0.18):
    ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=1.2, zorder=6))
    ax.plot([x - r * .7, x + r * .7], [y - r * .7, y + r * .7], color=INK, lw=1, zorder=7)
    ax.plot([x - r * .7, x + r * .7], [y + r * .7, y - r * .7], color=INK, lw=1, zorder=7)


def vessel(ax, x0, y0, w, h, level, jacket=False, closed=False):
    ax.add_patch(Rectangle((x0, y0), w, level, fc=WATER, ec="none", zorder=1))
    if closed:
        ax.plot([x0, x0, x0 + w, x0 + w, x0], [y0 + h, y0, y0, y0 + h, y0 + h], color=INK, lw=LW, zorder=3)
    else:
        ax.plot([x0, x0, x0 + w, x0 + w], [y0 + h, y0, y0, y0 + h], color=INK, lw=LW, zorder=3)
    ax.plot([x0, x0 + w], [y0 + level] * 2, color=BLUE, lw=1, zorder=2)
    if jacket:
        g = 0.22
        ax.plot([x0 - g, x0 - g, x0 + w + g, x0 + w + g], [y0 + level * .95, y0 - g, y0 - g, y0 + level * .95],
                color=INK, lw=1.4, zorder=3)


def agitator(ax, xc, ytop, ybot):
    ax.plot([xc, xc], [ytop, ybot], color=INK, lw=1.4, zorder=4)
    ax.add_patch(Rectangle((xc - .14, ytop), .28, .22, fc="white", ec=INK, lw=1.2, zorder=4))  # motor
    ax.add_patch(Ellipse((xc - .22, ybot), .42, .14, fc="white", ec=INK, lw=1.2, zorder=4))
    ax.add_patch(Ellipse((xc + .22, ybot), .42, .14, fc="white", ec=INK, lw=1.2, zorder=4))


def coil(ax, x0, x1, y, n=5, amp=0.16):
    """Serpentina de vapor dentro do tanque."""
    import numpy as np
    xs = np.linspace(x0, x1, 200)
    ys = y + amp * np.sin((xs - x0) / (x1 - x0) * n * 2 * np.pi)
    ax.plot(xs, ys, color="#b05a1e", lw=1.6, zorder=4)


def label(ax, x, y, s, **kw):
    kw.setdefault("fontsize", 10)
    ax.text(x, y, s, **kw)


# ------------------------------------------------------------------ tanque aquecido (base)
def heater_base(ax, x0=2.0, y0=1.2, w=3.2, h=3.0, lv=2.2, inlet=True, inlet_label=r"$F_i,\ T_i$"):
    vessel(ax, x0, y0, w, h, lv)
    agitator(ax, x0 + w * .45, y0 + h + .25, y0 + 1.1)
    coil(ax, x0 + .4, x0 + w - .4, y0 + .45)
    # vapor: entra por baixo à esquerda, condensado sai por baixo à direita
    sx, cx = x0 + .4, x0 + w - .4
    line(ax, [(sx, -0.9), (sx, y0 + .45)], arrow=False, color="#b05a1e", lw=1.6)
    line(ax, [(cx, y0 + .45), (cx, -0.9)], color="#b05a1e", lw=1.6)
    label(ax, sx - .1, -1.05, r"vapor $F_{st}$", ha="center", va="top", fontsize=9)
    label(ax, cx, -1.05, "condensado", ha="center", va="top", fontsize=9)
    # saída
    yo = y0 + .25
    line(ax, [(x0 + w, yo), (x0 + w + 3.6, yo)])
    label(ax, x0 + w + 3.6, yo + .12, r"$F,\ T$", ha="right", va="bottom")
    if inlet:
        line(ax, [(0.0, y0 + h + .9), (x0 + .7, y0 + h + .9), (x0 + .7, y0 + lv + .25)])
        label(ax, 0.05, y0 + h + 1.0, inlet_label, va="bottom")
    return dict(x0=x0, y0=y0, w=w, h=h, lv=lv, sx=sx, yo=yo)


def fig_1_1():
    fig, ax = new(7, 5.2, (-0.3, 9.2), (-1.7, 5.6))
    g = heater_base(ax)
    valve(ax, g["sx"], -0.1, actuator=False, vertical=True, tag="HV", tag_side="left")
    ax.annotate("", xy=(g["x0"] + g["w"] - .15, g["y0"] + g["lv"]), xytext=(g["x0"] + g["w"] - .15, g["y0"]),
                arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.1))
    label(ax, g["x0"] + g["w"] - .25, g["y0"] + g["lv"] * .62, r"$h$", color=BLUE, ha="right")
    label(ax, g["x0"] + .25, g["y0"] + g["lv"] * .62, r"$V$", color=BLUE)
    save(fig, "fig1_1_tanque_aquecido")


def fig_1_2():
    fig, ax = new(7.5, 5.2, (-0.3, 9.6), (-1.7, 5.6))
    g = heater_base(ax, inlet_label=r"$F_i,\ T_i$ (perturbações)")
    vt = valve(ax, g["sx"], -0.1, vertical=True, tag="TV-101", tag_side="right")
    # TT na saída, TC em painel
    tx = 6.6
    ax.plot([tx, tx], [g["yo"], g["yo"] + .55], color=INK, lw=1.2)
    bubble(ax, tx, g["yo"] + .9, "TT", "101")
    bubble(ax, 7.8, 3.6, "TC", "101", board=True)
    signal(ax, [(tx, g["yo"] + 1.26), (tx, 3.6), (7.44, 3.6)])
    signal(ax, [(7.8, 3.24), (7.8, -1.35), (0.6, -1.35), (0.6, -0.1), (vt[0], -0.1)])
    ax.annotate(r"set-point $T_s$", xy=(8.1, 3.85), xytext=(8.2, 4.6), fontsize=9,
                arrowprops=dict(arrowstyle="->", lw=1))
    save(fig, "fig1_2_realimentacao_temperatura")


def fig_1_3(variant):
    fig, ax = new(7.5, 5.6, (-0.4, 9.6), (-1.7, 6.8))
    g = heater_base(ax, inlet=(variant == "a"), inlet_label=r"$F_i,\ T_i = $ cte.")
    valve(ax, g["sx"], -0.1, actuator=False, vertical=True, tag="HV", tag_side="left")
    lt_x, lt_y = g["x0"] + g["w"] + .7, g["y0"] + g["lv"]
    bubble(ax, lt_x, lt_y + .2, "LT", "101")
    signal(ax, [(g["x0"] + g["w"], g["y0"] + g["lv"]), (lt_x - .36, lt_y + .2)])
    if variant == "a":      # manipula a vazão de saída
        vx = 6.7
        top = valve(ax, vx, g["yo"], tag="LV-101")
        bubble(ax, vx, 4.0, "LC", "101", board=True)
        signal(ax, [(lt_x, lt_y + .56), (lt_x, 4.0), (vx - .36, 4.0)])
        signal(ax, [(vx, 3.64), top])
        ax.annotate(r"set-point $h_s$", xy=(vx + .3, 4.25), xytext=(vx + .5, 5.0), fontsize=9,
                    arrowprops=dict(arrowstyle="->", lw=1))
    else:                   # manipula a vazão de entrada
        yi = g["y0"] + g["h"] + .9
        line(ax, [(0.0, yi), (g["x0"] + .7, yi), (g["x0"] + .7, g["y0"] + g["lv"] + .25)])
        label(ax, -0.3, yi + .1, r"$F_i,\ T_i = $ cte.", va="bottom", fontsize=9)
        vx = 2.05
        top = valve(ax, vx, yi, tag="LV-101")
        bubble(ax, 4.6, 6.3, "LC", "101", board=True)
        signal(ax, [(lt_x, lt_y + .56), (lt_x, 6.3), (4.96, 6.3)])
        signal(ax, [(4.24, 6.3), (vx, 6.3), top])
        ax.annotate(r"set-point $h_s$", xy=(4.85, 6.55), xytext=(5.6, 6.6), fontsize=9,
                    arrowprops=dict(arrowstyle="->", lw=1))
    save(fig, f"fig1_3{variant}_controle_nivel")


def fig_1_4():
    fig, ax = new(7.5, 5.2, (-0.6, 9.6), (-1.7, 5.6))
    g = heater_base(ax, inlet_label=r"$F_i = $ cte., $T_i$")
    vt = valve(ax, g["sx"], -0.1, vertical=True, tag="TV-101", tag_side="right")
    yi = g["y0"] + g["h"] + .9
    ax.plot([0.6, 0.6], [yi, yi - .45], color=INK, lw=1.2)
    bubble(ax, 0.6, yi - .8, "TT", "100")
    bubble(ax, 0.6, 2.2, "TY", "100", board=True)
    signal(ax, [(0.6, yi - 1.16), (0.6, 2.56)])
    signal(ax, [(0.6, 1.84), (0.6, -0.1), (vt[0], -0.1)])
    label(ax, -0.1, 2.2, "ante-\nalimentação", ha="right", va="center", fontsize=8)
    save(fig, "fig1_4_antealimentacao")


def fig_1_7():
    fig, ax = new(7.3, 4.6, (-0.8, 9.2), (-1.0, 5.0))
    x0, y0, w, h, lv = 2.2, 0.6, 3.0, 3.0, 2.3
    vessel(ax, x0, y0, w, h, lv, jacket=True)
    agitator(ax, x0 + w * .45, y0 + h + .25, y0 + .9)
    label(ax, x0 + w / 2, y0 + .35, r"A $\rightarrow$ B", ha="center", fontsize=10)
    line(ax, [(0.0, y0 + h + .8), (x0 + .7, y0 + h + .8), (x0 + .7, y0 + lv + .25)])
    label(ax, 0.05, y0 + h + .9, r"reagente $c_{Ai},\ T_i,\ F_i$", va="bottom", fontsize=9)
    yo = y0 + .3
    line(ax, [(x0 + w + .22, yo), (x0 + w + 3.6, yo)])
    label(ax, x0 + w + 3.6, yo + .12, r"produto $c_A,\ T,\ F$", ha="right", va="bottom", fontsize=9)
    # fluido refrigerante na camisa
    line(ax, [(0.0, y0 + .2), (x0 - .22, y0 + .2)], color="#2a7a4a", lw=1.6)
    label(ax, -0.7, y0 + .05, r"refrigerante $F_c,\ T_{ci}$", va="top", fontsize=9)
    line(ax, [(x0 + w + .22, y0 + lv * .9), (x0 + w + 2.2, y0 + lv * .9)], color="#2a7a4a", lw=1.6)
    label(ax, x0 + w + 2.25, y0 + lv * .9, r"$F_c,\ T_{co}$", va="center", fontsize=9)
    save(fig, "fig1_7_cstr_camisa")


def fig_1_10():
    fig, ax = new(7, 4.6, (-0.3, 9.4), (-1.6, 5.2))
    x0, y0, w, h, lv = 1.6, 0.6, 3.2, 3.0, 2.3
    vessel(ax, x0, y0, w, h, lv, jacket=True, closed=True)
    agitator(ax, x0 + w * .45, y0 + h + .25, y0 + .9)
    label(ax, x0 + w / 2, y0 + .35, r"A $\rightarrow$ B $\rightarrow$ C", ha="center")
    jy = y0 + lv * .9
    line(ax, [(8.6, jy), (x0 + w + .22, jy)], color="#b05a1e", lw=1.6)
    label(ax, 8.65, jy, r"vapor $Q(t)$", va="center", fontsize=9)
    top = valve(ax, 6.4, jy, tag="TV-101", tag_side="below")
    line(ax, [(x0 - .22, y0 + .2), (0.0, y0 + .2)], color="#b05a1e", lw=1.6)
    label(ax, -0.2, y0 + .05, "condensado", va="top", fontsize=9)
    bubble(ax, x0 + w + .9, y0 + 1.1, "TT", "101")
    signal(ax, [(x0 + w, y0 + 1.1), (x0 + w + .54, y0 + 1.1)])
    bubble(ax, 6.4, -0.6, "TC", "101", board=True)
    signal(ax, [(x0 + w + .9, y0 + .74), (x0 + w + .9, -0.6), (6.04, -0.6)])
    signal(ax, [(6.76, -0.6), (7.4, -0.6), (7.4, jy + 1.1), (6.4, jy + 1.1), top])
    label(ax, 7.5, -0.4, "perfil ótimo\n$Q(t)$ calculado", fontsize=8, va="center")
    save(fig, "fig1_10_reator_batelada")


if __name__ == "__main__":
    fig_1_1(); fig_1_2(); fig_1_3("a"); fig_1_3("b"); fig_1_4(); fig_1_7(); fig_1_10()
    print(sorted(f for f in os.listdir(OUT) if f.endswith(".png")))
