"""Figuras do capítulo 5 (Stephanopoulos, 1984, cap. 4: desenvolvimento de um modelo matemático), redesenhadas.

Uso:  python gerar_figuras_cap05.py <pasta_de_saida>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_figuras import BLUE, INK, LW, WATER, coil, label, line, new, signal  # noqa: E402
from matplotlib.patches import (Circle, FancyArrowPatch, FancyBboxPatch, PathPatch, Polygon,  # noqa: E402
                                Rectangle)
from matplotlib.path import Path  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)
STEAM, CW, FILL = "#b05a1e", "#2a7a4a", "#eef3f8"


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def arrow(ax, p0, p1, lw=1.4, color=INK, dashed=False):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=12, color=color, lw=lw,
                                 ls=(0, (4, 3)) if dashed else "-", zorder=3))


def block(ax, x, y, w, h, text, fs=9, fc="white"):
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc=fc, ec=INK, lw=1.5, zorder=4))
    label(ax, x, y, text, ha="center", va="center", fontsize=fs, zorder=5)


def body(ax, x, y, s=0.25):
    for t in ([(x - s, y + s * .6), (x - s, y - s * .6), (x, y)], [(x + s, y + s * .6), (x + s, y - s * .6), (x, y)]):
        ax.add_patch(Polygon(t, closed=True, fc="white", ec=INK, lw=1.4, zorder=5))


def hx(ax, x, y, r=0.3):
    ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=1.5, zorder=5))
    ax.plot([x - r * 1.2, x - r * .3, x + r * .3, x + r * 1.2], [y - r * 1.2, y + r * .2, y - r * .2, y + r * 1.2],
            color=INK, lw=1.2, zorder=6)


def drum_v(ax, x, y0, w, h, fc=FILL):
    ax.add_patch(FancyBboxPatch((x - w / 2, y0), w, h, boxstyle=f"round,pad=0,rounding_size={w / 2.2}",
                                fc=fc, ec=INK, lw=LW, zorder=3))


# ------------------------------------------------------------------ 5.1 antealimentação e inferencial
def fig_4_1_2():
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.6))
    for a in axs:
        a.set_aspect("equal"); a.axis("off")
    ax = axs[0]; ax.set_xlim(-0.2, 7.2); ax.set_ylim(-0.6, 4.6)
    block(ax, 4.2, 1.0, 1.8, .9, "Processo", fc=FILL)
    block(ax, 2.0, 2.9, 1.9, .8, "Controlador")
    arrow(ax, (4.2, 4.3), (4.2, 1.45))
    label(ax, 4.2, 4.4, "perturbação", ha="center", va="bottom", fontsize=8.5)
    arrow(ax, (4.2, 2.9), (2.95, 2.9), dashed=True)
    ax.add_patch(Circle((4.2, 2.9), .07, fc=INK, zorder=5))
    arrow(ax, (0.0, 1.0), (3.3, 1.0))
    arrow(ax, (2.0, 2.5), (2.0, 1.05), dashed=True)
    label(ax, 0.0, .85, "variável\nmanipulada", va="top", fontsize=8.5)
    arrow(ax, (5.1, 1.0), (7.0, 1.0))
    label(ax, 7.0, .85, "saída", ha="right", va="top", fontsize=8.5)
    ax.set_title("(a) antealimentação", fontsize=10)
    ax = axs[1]; ax.set_xlim(-0.2, 7.6); ax.set_ylim(-0.6, 4.6)
    block(ax, 3.6, 3.0, 1.8, .9, "Processo", fc=FILL)
    arrow(ax, (3.6, 4.3), (3.6, 3.45))
    label(ax, 3.6, 4.4, "perturbação", ha="center", va="bottom", fontsize=8.5)
    arrow(ax, (0.0, 3.0), (2.7, 3.0))
    label(ax, 0.0, 3.15, "variável\nmanipulada", va="bottom", fontsize=8.5)
    arrow(ax, (4.5, 3.0), (6.6, 3.0))
    label(ax, 6.65, 3.0, "variável\ncontrolada\n(não medida)", va="center", fontsize=8)
    arrow(ax, (3.6, 2.55), (3.6, -0.3))
    ax.add_patch(Circle((3.6, 1.0), .07, fc=INK, zorder=5))
    label(ax, 3.75, .7, "saída medida", fontsize=8.5, va="center")
    block(ax, 1.6, 1.0, 1.9, .8, "Controlador")
    arrow(ax, (3.6, 1.0), (2.55, 1.0), dashed=True)
    arrow(ax, (1.0, 1.4), (1.0, 2.95), dashed=True)
    ax.set_title("(b) controle inferencial", fontsize=10)
    fig.tight_layout()
    save(fig, "cap05_fig4_1_2_antealimentacao_inferencial")


# ------------------------------------------------------------------ 5.2 sistema genérico
def fig_4_3():
    fig, ax = new(7, 4.6, (-0.5, 10.5), (-0.6, 6.4))
    th = np.linspace(0, 2 * np.pi, 200)
    r = 1.9 + .25 * np.sin(3 * th) + .15 * np.cos(2 * th)
    xs, ys = 5 + 1.25 * r * np.cos(th), 3 + r * np.sin(th)
    ax.fill(xs, ys, fc=FILL, ec=INK, lw=1.8, zorder=2)
    label(ax, 5, 3.1, "Sistema", ha="center", va="center", fontsize=11, zorder=5)
    label(ax, 7.4, 5.5, "fronteira que\ndefine o sistema", fontsize=8.5)
    ins = [(1.0, 5.4, 3.3, 4.3), (0.4, 3.4, 2.7, 3.3), (1.0, 1.0, 3.0, 2.0)]
    for k, (x0, y0, x1, y1) in enumerate(ins, 1):
        arrow(ax, (x0, y0), (x1, y1))
        label(ax, x0 - .1, y0, str(k), ha="right", va="center", fontsize=9)
    label(ax, 0.2, 2.2, "entradas\n1 … N", ha="center", fontsize=8.5)
    outs = [(7.6, 3.9, 9.8, 4.4), (7.6, 2.6, 9.8, 2.3), (6.8, 1.4, 9.0, 0.4)]
    for k, (x0, y0, x1, y1) in enumerate(outs, 1):
        arrow(ax, (x0, y0), (x1, y1))
        label(ax, x1 + .1, y1, str(k) if k < 3 else "M", va="center", fontsize=9)
    label(ax, 9.9, 3.35, "saídas\n1 … M", ha="center", fontsize=8.5)
    ax.add_patch(FancyArrowPatch((5, 6.3), (5, 4.9), arrowstyle="<|-|>", mutation_scale=14, color=STEAM, lw=1.8))
    label(ax, 5.2, 6.0, r"$Q$  (calor)", fontsize=9.5, color=STEAM)
    ax.add_patch(FancyArrowPatch((5.6, 1.4), (5.6, -0.4), arrowstyle="<|-|>", mutation_scale=14, color=INK, lw=1.6))
    label(ax, 5.8, -0.3, r"$W_s$  (trabalho de eixo)", fontsize=9.5)
    save(fig, "cap05_fig4_3_sistema_generico")


# ------------------------------------------------------------------ 5.3 vaso de flash
def fig_4_6():
    fig, ax = new(6, 4.6, (-0.4, 8.6), (-0.6, 6.4))
    x, y0, w, h = 5.4, 0.6, 1.6, 4.6
    drum_v(ax, x, y0, w, h, fc="white")
    ax.add_patch(Rectangle((x - w / 2 + .05, y0 + .25), w - .1, 1.9, fc=WATER, ec="none", zorder=4))
    ax.plot([x - w / 2 + .05, x + w / 2 - .05], [y0 + 2.15] * 2, color=BLUE, lw=1.2, zorder=5)
    label(ax, x, 4.1, "vapor\n$y_A,\\ y_B$\n$p,\\ T$", ha="center", va="center", fontsize=9, zorder=6)
    label(ax, x, 1.5, "líquido\n$x_A,\\ x_B$", ha="center", va="center", fontsize=9, zorder=6)
    line(ax, [(0.0, 2.6), (x - w / 2, 2.6)])
    body(ax, 2.8, 2.6)
    label(ax, 0.0, 2.75, "alimentação $F$\n$c_A,\\ c_B$", fontsize=8.5, va="bottom")
    label(ax, 0.0, 2.45, "$p_f,\\ T_f$", fontsize=8.5, va="top")
    label(ax, 2.8, 2.25, "válvula", fontsize=8, ha="center", va="top")
    label(ax, 3.8, 2.75, "$p$", fontsize=9, va="bottom")
    line(ax, [(x, y0 + h), (x, 5.9), (7.8, 5.9)])
    label(ax, 7.85, 5.9, "$V$", fontsize=10, va="center")
    line(ax, [(x, y0), (x, 0.0), (7.8, 0.0)])
    label(ax, 7.85, 0.0, "$L$", fontsize=10, va="center")
    save(fig, "cap05_fig4_6_flash")


# ------------------------------------------------------------------ 5.4 tubo (tempo morto)
def fig_4_7a():
    fig, ax = new(7, 2.2, (-0.6, 10.6), (-1.0, 2.0))
    ax.add_patch(Rectangle((1.0, 0), 8.0, 1.0, fc=FILL, ec=INK, lw=1.8, zorder=2))
    ax.add_patch(Rectangle((1.0, -.12), 8.0, .12, fc="#c9c9c9", ec=INK, lw=.8, zorder=2, hatch="////"))
    ax.add_patch(Rectangle((1.0, 1.0), 8.0, .12, fc="#c9c9c9", ec=INK, lw=.8, zorder=2, hatch="////"))
    line(ax, [(-0.5, .5), (1.0, .5)])
    line(ax, [(9.0, .5), (10.5, .5)])
    label(ax, -0.5, .62, r"$T_{in}$", fontsize=10, va="bottom")
    label(ax, -0.5, .38, r"$U_{av}$", fontsize=10, va="top")
    label(ax, 10.5, .62, r"$T_{out}$", fontsize=10, va="bottom", ha="right")
    ax.add_patch(FancyArrowPatch((1.0, -.6), (9.0, -.6), arrowstyle="<|-|>", mutation_scale=12, color=INK, lw=1))
    label(ax, 5.0, -.55, "$L$", ha="center", va="bottom", fontsize=10)
    label(ax, 5.0, .5, "área da seção $A$   (isolamento térmico)", ha="center", va="center", fontsize=8.5,
          zorder=5)
    save(fig, "cap05_fig4_7a_tubo")


# ------------------------------------------------------------------ 5.5 processo de mistura
def fig_4_8():
    fig, ax = new(6.6, 4.6, (-0.6, 9.2), (-1.4, 5.6))
    x0, y0, w, h, lv = 2.0, 0.6, 4.0, 3.6, 2.8
    ax.add_patch(Rectangle((x0, y0), w, lv, fc=WATER, ec="none", zorder=1))
    ax.plot([x0, x0, x0 + w, x0 + w], [y0 + h, y0, y0, y0 + h], color=INK, lw=LW, zorder=3)
    ax.plot([x0, x0 + w], [y0 + lv] * 2, color=BLUE, lw=1, zorder=2)
    for k, (xx, t) in enumerate(((2.8, "corrente 1\n$c_{A1},\\ T_1,\\ F_1$"),
                                 (5.0, "corrente 2\n$c_{A2},\\ T_2,\\ F_2$"))):
        sx = 0.3 if k == 0 else 7.0
        line(ax, [(sx, 5.0), (xx, 5.0), (xx, y0 + lv + .3)])
        label(ax, sx if k == 0 else 7.0, 5.1, t, fontsize=8.5, va="bottom", ha="left" if k == 0 else "left")
    # serpentina
    coil(ax, x0 + .5, x0 + w - .5, y0 + .7)
    line(ax, [(8.2, 1.3), (x0 + w - .5, 1.3), (x0 + w - .5, y0 + .7)], arrow=False, color=STEAM, lw=1.5)
    line(ax, [(x0 + .5, y0 + .7), (-0.2, y0 + .7)], color=STEAM, lw=1.5)
    label(ax, 8.25, 1.3, "$Q$\n(calor fornecido\nou removido)", fontsize=8, va="center")
    # saída
    line(ax, [(x0 + w / 2, y0), (x0 + w / 2, -.9), (8.2, -.9)])
    label(ax, 8.25, -.9, "corrente 3\n$c_{A3},\\ T_3,\\ F_3$", fontsize=8.5, va="center")
    ax.annotate("", xy=(x0 + .25, y0), xytext=(x0 + .25, y0 + lv),
                arrowprops=dict(arrowstyle="<|-|>", color=BLUE, lw=1.1))
    label(ax, x0 + .4, y0 + lv - .4, "$h$", color=BLUE, fontsize=10)
    label(ax, x0 + 1.4, y0 + 2.0, "$V = A\\,h$", color=BLUE, fontsize=10)
    save(fig, "cap05_fig4_8_mistura")


# ------------------------------------------------------------------ 5.5 trocador tubular
def fig_4_9():
    fig, ax = new(7.4, 3.4, (-1.0, 11.4), (-2.2, 3.4))
    ax.add_patch(Rectangle((1.0, -1.2), 8.4, 3.4, fc="#fbefe6", ec=INK, lw=1.8, zorder=1))
    ax.add_patch(Rectangle((1.0, 0.0), 8.4, 1.0, fc=WATER, ec=INK, lw=1.6, zorder=2))
    line(ax, [(-0.8, .5), (1.0, .5)])
    line(ax, [(9.4, .5), (11.2, .5)])
    label(ax, -0.8, .62, "líquido\n$T_1$", fontsize=9, va="bottom")
    label(ax, 11.2, .62, "$T_2$", fontsize=10, va="bottom", ha="right")
    line(ax, [(10.8, 1.8), (9.4, 1.8)], color=STEAM, lw=1.6)
    line(ax, [(1.0, 1.8), (-0.4, 1.8)], color=STEAM, lw=1.6)
    line(ax, [(10.8, -.8), (9.4, -.8)], color=STEAM, lw=1.6)
    line(ax, [(1.0, -.8), (-0.4, -.8)], color=STEAM, lw=1.6)
    label(ax, 10.85, 1.8, "vapor", fontsize=8.5, color=STEAM, va="center")
    label(ax, 10.85, -.8, "vapor", fontsize=8.5, color=STEAM, va="center")
    for xx in (4.4, 5.8):
        ax.plot([xx, xx], [-0.1, 1.1], color=INK, lw=1.1, ls="--", zorder=3)
    label(ax, 4.35, .5, r"$T|_z$", ha="right", va="center", fontsize=9.5, zorder=4)
    label(ax, 5.85, .5, r"$T|_{z+\Delta z}$", ha="left", va="center", fontsize=9.5, zorder=4)
    ax.add_patch(FancyArrowPatch((4.4, -.35), (5.8, -.35), arrowstyle="<|-|>", mutation_scale=10, color=INK, lw=1))
    label(ax, 5.1, -.42, r"$\Delta z$", ha="center", va="top", fontsize=9.5)
    arrow(ax, (1.0, 2.9), (2.4, 2.9))
    label(ax, 2.5, 2.9, "$z$", va="center", fontsize=10)
    ax.plot([1.0, 1.0], [2.2, 2.9], color=INK, lw=1, ls=":")
    save(fig, "cap05_fig4_9_trocador_tubular")


# ------------------------------------------------------------------ 5.5 coluna de destilação binária
def fig_4_10():
    fig, ax = new(7.4, 6.6, (-1.2, 11.6), (-1.6, 9.6))
    xc, y0, w, h = 3.4, 0.6, 1.8, 7.0
    drum_v(ax, xc, y0, w, h, fc="white")
    ax.add_patch(Rectangle((xc - w / 2 + .05, y0 + .3), w - .1, 1.2, fc=WATER, ec="none", zorder=4))
    label(ax, xc, y0 + .8, "$M_B$", ha="center", fontsize=9, zorder=6)
    trays = np.linspace(2.1, 6.9, 7)
    for k, yy in enumerate(trays):
        x1, x2 = (xc - w / 2, xc + w / 2 - .45) if k % 2 == 0 else (xc - w / 2 + .45, xc + w / 2)
        ax.plot([x1, x2], [yy, yy], color=INK, lw=1.2, zorder=5)
    label(ax, xc - w / 2 - .1, trays[-1], "$N$", fontsize=9, ha="right", va="center")
    label(ax, xc + w / 2 + .1, trays[3] + .15, "$f$", fontsize=9)
    label(ax, xc + w / 2 + .1, trays[0] + .15, "$1$", fontsize=9)
    # alimentação
    line(ax, [(-1.0, trays[3] + .3), (xc - w / 2, trays[3] + .3)])
    label(ax, -1.0, trays[3] + .45, "alimentação\n$F_f,\\ c_f$", fontsize=8.5, va="bottom")
    # topo: condensador, tambor, refluxo, destilado
    cx, cy = 7.0, 8.7
    line(ax, [(xc, y0 + h), (xc, cy), (cx - .3, cy)], arrow=False)
    hx(ax, cx, cy)
    label(ax, cx - .45, cy + .1, "água de\nresfriamento", fontsize=7.5, color=CW, va="bottom", ha="right")
    ax.plot([cx, cx], [cy - .3, 7.55], color=INK, lw=LW)
    ax.add_patch(FancyBboxPatch((cx - 1.0, 6.95), 2.0, .6, boxstyle="round,pad=0,rounding_size=.3", fc=WATER,
                                ec=INK, lw=1.5, zorder=4))
    label(ax, cx, 7.25, "$M_{RD}$", ha="center", va="center", fontsize=9, zorder=6)
    ax.plot([cx, cx], [6.95, 6.3], color=INK, lw=LW)
    line(ax, [(cx, 6.3), (10.6, 6.3)])
    label(ax, 9.35, 6.15, "destilado\n$F_D,\\ x_D$", fontsize=8.5, va="top")
    line(ax, [(cx, 6.3), (5.6, 6.3), (5.6, trays[-1] + .35), (xc + w / 2, trays[-1] + .35)])
    label(ax, 5.7, 6.9, "$F_R$", fontsize=9)
    # fundo: refervedor e produto
    rx, ry = 6.4, 1.2
    line(ax, [(xc, y0), (xc, -.6), (10.6, -.6)])
    label(ax, 9.35, -.75, "produto de\nfundo $F_B,\\ x_B$", fontsize=8.5, va="top")
    ax.plot([rx, rx], [-.6, ry - .3], color=INK, lw=1.4)
    hx(ax, rx, ry)
    line(ax, [(rx, ry + .3), (rx, 1.9), (xc + w / 2, 1.9)])
    label(ax, 6.0, 2.0, "$V$", fontsize=9)
    label(ax, rx + .45, ry, "vapor", fontsize=8, color=STEAM, va="center")
    # fronteira
    ax.add_patch(Rectangle((1.6, -1.1), 7.6, 10.4, fc="none", ec=INK, lw=1.0, ls=(0, (5, 4)), zorder=1))
    label(ax, 9.1, -1.0, "fronteira do sistema", fontsize=7.5, ha="right", va="bottom", style="italic")
    save(fig, "cap05_fig4_10_coluna_binaria")


def fig_4_11():
    fig, axs = plt.subplots(2, 2, figsize=(10, 9))
    axs = axs.ravel()
    for a in axs:
        a.set_aspect("equal"); a.axis("off"); a.set_xlim(-1.8, 5.8); a.set_ylim(-1.5, 4.9)

    def prato(ax, s, wall=(0, 4.2)):
        """Prato com acúmulo M_s em y = 1.8 e o prato de cima em y = 3.4."""
        ax.plot([0, 0], wall, color=INK, lw=LW); ax.plot([3, 3], wall, color=INK, lw=LW)
        ax.plot([.6, 3.0], [1.8, 1.8], color=INK, lw=1.6); ax.plot([.6, .6], [1.8, 1.3], color=INK, lw=1.2)
        ax.add_patch(Rectangle((.6, 1.8), 2.4, .35, fc=WATER, ec="none", zorder=0))
        arrow(ax, (1.6, 2.2), (1.6, 3.3)); label(ax, 1.75, 2.75, f"$V_{{{s}}},\\ y_{{{s}}}$", fontsize=9)
        arrow(ax, (.3, 1.7), (.3, .4)); label(ax, .4, .8, f"$L_{{{s}}},\\ x_{{{s}}}$", fontsize=9)
        label(ax, 1.9, 2.0, f"$M_{{{s}}}$", fontsize=9, ha="center", va="center", color=BLUE)

    # (a) prato de alimentação e (d) prato genérico
    for ax, s, title in ((axs[0], "f", "(a) prato de alimentação $f$"), (axs[3], "i", "(d) prato genérico $i$")):
        prato(ax, s)
        ax.plot([0, 2.4], [3.4, 3.4], color=INK, lw=1.6); ax.plot([2.4, 2.4], [3.4, 2.9], color=INK, lw=1.2)
        arrow(ax, (2.7, 3.9), (2.7, 2.6)); label(ax, 3.15, 3.3, f"$L_{{{s}+1}}$", fontsize=9)
        arrow(ax, (1.6, .2), (1.6, 1.7)); label(ax, 1.75, .7, f"$V_{{{s}-1}}$", fontsize=9)
        if s == "f":
            arrow(ax, (-1.7, 2.3), (0, 2.3)); label(ax, -1.7, 2.45, "$F_f,\\ c_f$", fontsize=9, va="bottom")
        ax.set_title(title, fontsize=10)

    # (b) prato do topo N, condensador e tambor de refluxo
    ax = axs[1]
    prato(ax, "N", wall=(0, 3.6))
    ax.plot([0, 3], [3.6, 3.6], color=INK, lw=LW)
    arrow(ax, (1.6, .2), (1.6, 1.7)); label(ax, 1.75, .7, "$V_{N-1}$", fontsize=9)
    line(ax, [(1.6, 3.6), (1.6, 4.4), (4.8, 4.4), (4.8, 3.65)])
    hx(ax, 3.4, 4.4, r=.28); label(ax, 3.4, 4.8, "condensador", fontsize=8, ha="center")
    ax.add_patch(FancyBboxPatch((4.15, 3.0), 1.3, .6, boxstyle="round,pad=0,rounding_size=.3",
                                fc=WATER, ec=INK, lw=1.5, zorder=4))
    label(ax, 4.8, 3.3, "$M_{RD},\\ x_D$", fontsize=9, ha="center", va="center", zorder=5)
    line(ax, [(4.8, 3.0), (4.8, 2.4), (3.0, 2.4)]); label(ax, 3.7, 2.5, "$F_R$", fontsize=9)
    line(ax, [(4.8, 2.4), (4.8, 1.0), (5.7, 1.0)]); label(ax, 5.7, 1.1, "$F_D,\\ x_D$", fontsize=9, ha="right", va="bottom")
    ax.set_title("(b) prato do topo $N$ e tambor de refluxo", fontsize=10)

    # (c) prato 1, base da coluna e refervedor
    ax = axs[2]
    ax.plot([0, 0], [0, 4.6], color=INK, lw=LW); ax.plot([3, 3], [0, 4.6], color=INK, lw=LW)
    ax.plot([0, 3], [0, 0], color=INK, lw=LW)
    ax.plot([.6, 3.0], [2.8, 2.8], color=INK, lw=1.6); ax.plot([.6, .6], [2.8, 2.3], color=INK, lw=1.2)
    ax.add_patch(Rectangle((.6, 2.8), 2.4, .35, fc=WATER, ec="none", zorder=0))
    label(ax, 1.9, 3.0, "$M_1$", fontsize=9, ha="center", va="center", color=BLUE)
    arrow(ax, (2.7, 4.5), (2.7, 3.3)); label(ax, 3.15, 4.0, "$L_2$", fontsize=9)
    arrow(ax, (1.6, 3.25), (1.6, 4.4)); label(ax, 1.75, 3.8, "$V_1,\\ y_1$", fontsize=9)
    arrow(ax, (.3, 2.7), (.3, 1.2)); label(ax, .4, 1.9, "$L_1,\\ x_1$", fontsize=9)
    arrow(ax, (1.6, 1.3), (1.6, 2.7)); label(ax, 1.75, 1.9, "$V,\\ y_B$", fontsize=9)
    ax.add_patch(Rectangle((0, 0), 3, 1.0, fc=WATER, ec="none", zorder=0))
    label(ax, 1.5, .5, "$M_B,\\ x_B$", fontsize=9, ha="center", va="center", color=BLUE)
    line(ax, [(2.2, 0), (2.2, -.7), (4.3, -.7), (4.3, 1.2), (3.0, 1.2)])
    hx(ax, 4.3, .25, r=.28); label(ax, 4.7, .25, "refervedor", fontsize=8, va="center")
    label(ax, 3.6, 1.3, "$V$", fontsize=9)
    line(ax, [(.9, 0), (.9, -1.3)]); label(ax, 1.05, -1.2, "$F_B,\\ x_B$", fontsize=9)
    ax.set_title("(c) prato 1, base da coluna e refervedor", fontsize=10)
    fig.tight_layout()
    save(fig, "cap05_fig4_11_pratos")


# ------------------------------------------------------------------ 5.6 FCC
def fig_4_12():
    fig, ax = new(7, 4.2, (-0.6, 10.4), (-1.4, 5.4))
    block(ax, 2.0, 2.6, 1.9, 2.4, "Regenerador", fs=8.5, fc=FILL)
    block(ax, 7.0, 2.6, 1.4, 2.4, "Reator", fs=8.5, fc=FILL)
    line(ax, [(2.0, 3.8), (2.0, 5.1)])
    label(ax, 2.15, 5.0, "CO$_2$, H$_2$O", fontsize=8.5)
    line(ax, [(7.0, 3.8), (7.0, 4.6), (9.8, 4.6)])
    label(ax, 9.8, 4.7, "produtos (para os\nseparadores)", fontsize=8.5, ha="right", va="bottom")
    line(ax, [(6.3, 3.4), (2.95, 3.4)])
    label(ax, 4.5, 3.5, "catalisador desativado", fontsize=8, ha="center", va="bottom")
    line(ax, [(2.3, 1.4), (2.3, .6), (7.3, .6), (7.3, 1.4)])
    label(ax, 4.8, .45, "catalisador regenerado", fontsize=8, ha="center", va="top")
    line(ax, [(0.2, -.2), (1.7, -.2), (1.7, 1.4)])
    label(ax, 0.2, -.1, "ar", fontsize=8.5, va="bottom")
    line(ax, [(9.8, -.8), (6.7, -.8), (6.7, 1.4)])
    label(ax, 9.8, -.7, "carga de óleo pesado", fontsize=8.5, ha="right", va="bottom")
    save(fig, "cap05_fig4_12_fcc")


# ------------------------------------------------------------------ esboços qualitativos (eixos sem escala)
def _eixos(w=5.2, h=3.6, xl="", yl=""):
    fig, ax = plt.subplots(figsize=(w, h))
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.plot(1, 0, ">", color=INK, transform=ax.get_yaxis_transform(), clip_on=False)
    ax.plot(0, 1, "^", color=INK, transform=ax.get_xaxis_transform(), clip_on=False)
    ax.set_xlabel(xl, loc="right"); ax.set_ylabel(yl, loc="top")
    return fig, ax


def fig_4_13():
    fig, ax = _eixos(xl="vazão de carga", yl="temperatura do reator")
    x = np.linspace(1.2, 9.2, 200)
    ax.plot(x, 1.6 + 30 / (x + 2.2), color="C0", lw=2.2)
    label(ax, 3.0, 8.2, "modelo de Lee–Kugelman", fontsize=9, color="C0")
    # curva em S (multiplicidade de estados estacionários): x(u) = x0 + c u - k u^3, u = T - Tm
    u = np.linspace(-2.5, 2.6, 300)
    ax.plot(5.6 + 1.0 * u - 0.32 * u ** 3, 3.6 + 0.9 * u, color="C3", lw=2.2)
    label(ax, 5.4, 0.4, "modelo de Iscol", fontsize=9, color="C3")
    save(fig, "cap05_fig4_13_modelos_fcc")


def fig_q4_1():
    fig, ax = _eixos(xl="tempo", yl="concentração de B")
    t = np.linspace(0, 9.4, 200)
    for cmax, tau, nome in ((8.6, 2.2, "$T_3$"), (6.0, 2.0, "$T_2$"), (3.2, 1.6, "temperatura $T_1$")):
        ax.plot(t, cmax * (1 - np.exp(-t / tau)), color=INK, lw=2)
        label(ax, 9.5 if nome != "temperatura $T_1$" else 6.6, cmax - .1 if nome != "temperatura $T_1$" else cmax - 1.0,
              nome, fontsize=9, va="center")
    save(fig, "cap05_figQ4_1")


def fig_q4_2():
    fig, ax = _eixos(xl="tempo", yl="concentração")
    t = np.linspace(0, 9.4, 300)
    ax.plot(t, 8.0 * (1 - np.exp(-t / 3.0)), color=INK, lw=2)
    tb = np.clip(t - 2.6, 0, None)
    ax.plot(t[t >= 2.6], (7.6 * (1 - np.exp(-tb / 3.4)))[t >= 2.6], color=INK, lw=2)
    label(ax, 5.2, 7.5, "processo A", fontsize=9)
    label(ax, 7.4, 4.0, "processo B", fontsize=9)
    label(ax, 0, -0.7, "$t = 0$", fontsize=9, ha="center", va="top")
    save(fig, "cap05_figQ4_2")


if __name__ == "__main__":
    fig_4_1_2(); fig_4_3(); fig_4_6(); fig_4_7a(); fig_4_8(); fig_4_9(); fig_4_10(); fig_4_11(); fig_4_12()
    fig_4_13(); fig_q4_1(); fig_q4_2()
    print(sorted(f for f in os.listdir(OUT) if f.startswith("cap05")))
