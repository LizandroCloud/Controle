"""Figuras estilo P&ID (ISA-5.1) e diagramas para o notebook do capítulo 1."""
import sys, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle, FancyBboxPatch, Arc, FancyArrowPatch

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
LW = 2.0          # linha de processo
SIG = 1.2         # linha de sinal
INK = "#1a1a1a"
WATER = "#cfe3f5"


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_aspect("equal"); ax.axis("off")
    return fig, ax


def proc_line(ax, pts, arrow=True):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=INK, lw=LW, solid_capstyle="butt", zorder=2)
    if arrow:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        ax.annotate("", xy=(x1, y1), xytext=(x0 + 0.85 * (x1 - x0), y0 + 0.85 * (y1 - y0)),
                    arrowprops=dict(arrowstyle="-|>,head_width=0.35,head_length=0.7",
                                    color=INK, lw=LW), zorder=3)


def signal(ax, pts):
    """Sinal elétrico (ISA-5.1): linha tracejada."""
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=INK, lw=SIG, ls=(0, (5, 3)), zorder=2)


def valve(ax, x, y, s=0.32, actuator=False, label=None, vertical=False):
    """Válvula globo (gravata-borboleta). actuator=True -> válvula de controle com atuador diafragma."""
    if not vertical:
        tri1 = [(x - s, y + s * 0.6), (x - s, y - s * 0.6), (x, y)]
        tri2 = [(x + s, y + s * 0.6), (x + s, y - s * 0.6), (x, y)]
    else:
        tri1 = [(x - s * 0.6, y + s), (x + s * 0.6, y + s), (x, y)]
        tri2 = [(x - s * 0.6, y - s), (x + s * 0.6, y - s), (x, y)]
    for t in (tri1, tri2):
        ax.add_patch(Polygon(t, closed=True, fc="white", ec=INK, lw=1.5, zorder=4))
    if actuator:
        ax.plot([x, x], [y, y + 0.55], color=INK, lw=1.5, zorder=4)
        ax.add_patch(Arc((x, y + 0.55), 0.62, 0.5, theta1=0, theta2=180, color=INK, lw=1.5, zorder=4))
        ax.plot([x - 0.31, x + 0.31], [y + 0.55, y + 0.55], color=INK, lw=1.5, zorder=4)
    if label:
        ax.text(x, y - 0.45, label, ha="center", va="top", fontsize=9)


def bubble(ax, x, y, func, tag, board=False, r=0.42):
    """Balão de instrumento. board=True -> linha horizontal (painel na sala de controle)."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=1.5, zorder=5))
    if board:
        ax.plot([x - r, x + r], [y, y], color=INK, lw=1.2, zorder=6)
        ax.text(x, y + r * 0.42, func, ha="center", va="center", fontsize=10, weight="bold", zorder=7)
        ax.text(x, y - r * 0.45, tag, ha="center", va="center", fontsize=9, zorder=7)
    else:
        ax.text(x, y + r * 0.3, func, ha="center", va="center", fontsize=10, weight="bold", zorder=7)
        ax.text(x, y - r * 0.35, tag, ha="center", va="center", fontsize=9, zorder=7)


def tank(ax, x0, y0, w, h, level):
    ax.add_patch(Rectangle((x0, y0), w, level, fc=WATER, ec="none", zorder=1))
    ax.plot([x0, x0, x0 + w, x0 + w], [y0 + h, y0, y0, y0 + h], color=INK, lw=LW, zorder=3)
    # superfície do líquido
    ax.plot([x0, x0 + w], [y0 + level, y0 + level], color="#3c78b4", lw=1.0, zorder=2)
    ax.text(x0 + w * 0.5, y0 + level + 0.12, "▽", ha="center", va="bottom", fontsize=9, color="#3c78b4")


def legend_box(ax, x, y, lines):
    ax.text(x, y, "\n".join(lines), fontsize=8, va="top", ha="left",
            bbox=dict(boxstyle="round,pad=0.4", fc="#f7f7f7", ec="#999999"))


# ---------------------------------------------------------------- Figura 1
def fig_tanque_aberto():
    fig, ax = new(7.5, 4.6)
    x0, y0, w, h, lv = 2.0, 0.6, 2.6, 3.2, 2.0
    tank(ax, x0, y0, w, h, lv)
    ax.text(x0 + w / 2, y0 - 0.15, "TQ-101", ha="center", va="top", fontsize=10, weight="bold")
    ax.text(x0 + w / 2, y0 + 0.9, "área A", ha="center", fontsize=9)
    # entrada
    proc_line(ax, [(0.2, 4.4), (x0 + 0.8, 4.4), (x0 + 0.8, 3.0)])
    ax.text(0.25, 4.5, r"$F_i$", fontsize=12, va="bottom")
    # nível h
    ax.annotate("", xy=(x0 + w - 0.35, y0 + lv), xytext=(x0 + w - 0.35, y0),
                arrowprops=dict(arrowstyle="<->", color="#3c78b4", lw=1.2))
    ax.text(x0 + w - 0.45, y0 + lv / 2, r"$h$", fontsize=12, ha="right", va="center", color="#3c78b4")
    # saída com válvula manual (resistência R)
    yo = y0 + 0.25
    proc_line(ax, [(x0 + w, yo), (8.6, yo)])
    valve(ax, 6.0, yo, label="HV-101\n(resistência R)")
    ax.text(8.6, yo + 0.12, r"$F_o = h/R$", fontsize=12, ha="right", va="bottom")
    # indicador de nível local
    bubble(ax, 6.0, 3.0, "LI", "101")
    signal(ax, [(x0 + w, 2.2), (5.2, 2.2), (5.2, 3.0), (5.58, 3.0)])
    ax.set_xlim(0, 9); ax.set_ylim(-0.9, 5.0)
    fig.savefig(f"{OUT}/pid_tanque_nivel.png", dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- Figura 2
def fig_tanque_controle():
    fig, ax = new(8.5, 5.0)
    x0, y0, w, h, lv = 2.0, 0.6, 2.6, 3.2, 2.0
    tank(ax, x0, y0, w, h, lv)
    ax.text(x0 + w / 2, y0 - 0.15, "TQ-101", ha="center", va="top", fontsize=10, weight="bold")
    proc_line(ax, [(0.2, 4.4), (x0 + 0.8, 4.4), (x0 + 0.8, 3.0)])
    ax.text(0.25, 4.5, r"$F_i$ (perturbação)", fontsize=11, va="bottom")
    yo = y0 + 0.25
    proc_line(ax, [(x0 + w, yo), (9.6, yo)])
    valve(ax, 6.6, yo, actuator=True, label="LV-101")
    ax.text(9.6, yo + 0.15, r"$F_o$ (manipulada)", fontsize=11, ha="right", va="bottom")
    # transmissor de nível (campo)
    bubble(ax, 5.3, 2.6, "LT", "101")
    signal(ax, [(x0 + w, 2.6), (4.88, 2.6)])
    # controlador indicador de nível (painel)
    bubble(ax, 6.6, 4.0, "LIC", "101", board=True)
    signal(ax, [(5.3, 3.02), (5.3, 4.0), (6.18, 4.0)])
    signal(ax, [(6.6, 3.58), (6.6, yo + 0.8)])
    ax.annotate("set-point $h_{sp}$", xy=(7.02, 4.15), xytext=(7.7, 4.7), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=INK, lw=1))
    legend_box(ax, 0.2, -0.75, ["Legenda (ISA-5.1):   ——  linha de processo      - - -  sinal elétrico      ○  instrumento de campo      ⊖  instrumento em painel",
                              "LT  transmissor de nível      LIC  controlador indicador de nível      LV  válvula de controle (com atuador)"])
    ax.set_xlim(0, 10); ax.set_ylim(-1.7, 5.1)
    fig.savefig(f"{OUT}/pid_controle_nivel.png", dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- Figura 3
def box(ax, x, y, w, h, text, fc="white", fs=11):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.05,rounding_size=0.15",
                                fc=fc, ec=INK, lw=1.5, zorder=3))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, zorder=4)


def arrow(ax, p0, p1, text=None, both=False, off=(0, 0.18)):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="<|-|>" if both else "-|>", mutation_scale=14,
                                 color=INK, lw=1.4, zorder=2))
    if text:
        ax.text((p0[0] + p1[0]) / 2 + off[0], (p0[1] + p1[1]) / 2 + off[1], text,
                ha="center", va="bottom", fontsize=9)


def fig_treinamento():
    fig, ax = new(8, 2.4)
    box(ax, 1.2, 1, 2.0, 1.0, "treinamento\n(operador)", fc="#fff4d6")
    box(ax, 4.5, 1, 2.0, 1.0, "modelo\ndinâmico", fc="#e3effa")
    box(ax, 7.8, 1, 2.0, 1.0, "processo real\n(planta)", fc="#e6f2e6")
    arrow(ax, (2.25, 1), (3.45, 1), "simulações", both=True)
    arrow(ax, (5.55, 1), (6.75, 1), "representa", both=True)
    ax.set_xlim(0, 9); ax.set_ylim(0.2, 1.8)
    fig.savefig(f"{OUT}/treinamento_modelo_processo.png", dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- Figura 4
def fig_bloco_primeira_ordem():
    fig, ax = new(7, 1.8)
    box(ax, 3.5, 1, 2.4, 1.0, r"$\dfrac{K_p}{\tau_p s + 1}$", fs=14)
    arrow(ax, (0.6, 1), (2.25, 1), "Entrada  $F(s)$")
    arrow(ax, (4.75, 1), (6.4, 1), "Saída  $Y(s)$")
    ax.set_xlim(0.3, 6.7); ax.set_ylim(0.3, 1.7)
    fig.savefig(f"{OUT}/bloco_primeira_ordem.png", dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)


fig_tanque_aberto(); fig_tanque_controle(); fig_treinamento(); fig_bloco_primeira_ordem()
print(sorted(os.listdir(OUT)))
