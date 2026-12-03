"""Figuras do capítulo 17 (Stephanopoulos, 1984, cap. 17: análise da resposta em frequência), redesenhadas.

As curvas são calculadas a partir das funções de transferência do texto; as assíntotas aparecem tracejadas.

Uso:  python gerar_figuras_cap17.py <pasta_de_saida>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_figuras import INK, label, line, summing  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)
ASS = dict(color="#555555", lw=1.1, ls=(0, (5, 3)))     # assíntotas
CUR = dict(color=INK, lw=2.0)                           # curva exata
GRID = dict(color="#cccccc", lw=.6)


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def bode_axes(xlabel, w=6.2, h=5.6, ratio=(1.7, 1)):
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(w, h), sharex=True, gridspec_kw=dict(height_ratios=ratio))
    for a in (a1, a2):
        a.grid(True, which="major", **GRID)
        a.set_xscale("log")
    a1.set_yscale("log")
    a2.set_xlabel(xlabel)
    a2.set_ylabel(r"$\phi$")
    return fig, a1, a2


def deg_ticks(ax, ticks):
    ax.set_yticks(ticks)
    ax.set_yticklabels([f"{t:g}°" for t in ticks])


def slope_tag(ax, x, y, s, **kw):
    ax.text(x, y, s, fontsize=9, ha="center", va="center",
            bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="#888888", lw=.6), **kw)


# ------------------------------------------------------------------ 17.1
def fig_17_1():
    tau, Kp, A, w = 1.0, 1.0, 1.0, 1.6
    AR = Kp / np.sqrt(tau**2 * w**2 + 1); phi = np.arctan(-w * tau)
    t = np.linspace(0, 14, 1500)
    u = A * np.sin(w * t)
    y = Kp * A * w * tau / (tau**2 * w**2 + 1) * np.exp(-t / tau) + AR * A * np.sin(w * t + phi)
    fig, ax = plt.subplots(figsize=(8, 3.8))
    ax.axhline(0, color=INK, lw=.8)
    for v in (A, -A, AR * A, -AR * A):
        ax.axhline(v, color="#999999", lw=.7, ls=(0, (5, 4)))
    ax.plot(t, u, color="C0", lw=2, label="onda de entrada  $f(t) = A\\,\\sin\\omega t$")
    ax.plot(t, y, color="C3", lw=2, label="onda de saída  $y(t)$")
    # defasagem entre picos
    tp_in = (np.pi / 2 + 2 * np.pi * 2) / w
    tp_out = tp_in - phi / w
    ax.annotate("", xy=(tp_out, 1.22), xytext=(tp_in, 1.22), arrowprops=dict(arrowstyle="<|-|>", lw=1))
    ax.plot([tp_in, tp_in], [A, 1.3], color="#666666", lw=.8); ax.plot([tp_out, tp_out], [AR * A, 1.3], color="#666666", lw=.8)
    ax.text((tp_in + tp_out) / 2, 1.33, "defasagem (atraso)", ha="center", va="bottom", fontsize=9)
    ta = 3 * np.pi / 2 / w + 2 * np.pi / w * 2
    ax.annotate("", xy=(ta, -A), xytext=(ta, 0), arrowprops=dict(arrowstyle="-|>", lw=1))
    ax.text(ta + .12, -A / 2, "$A$", fontsize=10, va="center")
    tb = ta - phi / w + .05
    ax.annotate("", xy=(tb, -AR * A), xytext=(tb, 0), arrowprops=dict(arrowstyle="-|>", lw=1, color="C3"))
    ax.text(tb + .12, -AR * A * .55, "$B = A\\cdot$AR", fontsize=10, color="C3", va="center")
    ax.annotate("", xy=(14, -1.32), xytext=(6.5, -1.32), arrowprops=dict(arrowstyle="<|-|>", lw=1))
    ax.text(10.25, -1.28, "resposta periódica final", ha="center", va="bottom", fontsize=9)
    ax.set_ylim(-1.5, 1.55); ax.set_xlim(0, 14)
    ax.set_xlabel("tempo"); ax.set_yticks([0]); ax.set_xticks([])
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="upper left", fontsize=9, framealpha=1)
    save(fig, "cap17_fig17_1_resposta_senoidal")


def fig_17_2():
    fig, ax = plt.subplots(figsize=(4.6, 4.0))
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-.6, 4.2); ax.set_ylim(-.6, 3.6)
    ax.add_patch(FancyArrowPatch((-.4, 0), (4.0, 0), arrowstyle="-|>", mutation_scale=12, color=INK, lw=1.3))
    ax.add_patch(FancyArrowPatch((0, -.4), (0, 3.4), arrowstyle="-|>", mutation_scale=12, color=INK, lw=1.3))
    a, b = 3.0, 2.2
    ax.plot([0, a], [0, b], color="C3", lw=2); ax.plot(a, b, "o", color="C3")
    ax.plot([a, a], [0, b], color="#777777", lw=1, ls=(0, (4, 3))); ax.plot([0, a], [b, b], color="#777777", lw=1, ls=(0, (4, 3)))
    th = np.linspace(0, np.arctan2(b, a), 40)
    ax.plot(.8 * np.cos(th), .8 * np.sin(th), color=INK, lw=1)
    label(ax, .95, .28, r"$\theta$", fontsize=11)
    label(ax, a + .1, b + .12, r"$W = a + jb$", fontsize=11)
    label(ax, 1.25, 1.25, r"$|W|$", fontsize=11, color="C3", ha="right")
    label(ax, a, -.12, "$a$", fontsize=11, ha="center", va="top")
    label(ax, -.1, b, "$b$", fontsize=11, ha="right", va="center")
    label(ax, 4.0, .1, "eixo real", fontsize=9, ha="right", va="bottom")
    label(ax, .1, 3.4, "eixo imaginário", fontsize=9, va="top")
    save(fig, "cap17_fig17_2_plano_complexo")


# ------------------------------------------------------------------ Bode: sistemas simples
def fig_17_3():
    x = np.logspace(-2, 2, 400)
    fig, a1, a2 = bode_axes(r"$\tau_p\,\omega$")
    a1.plot(x, 1 / np.sqrt(1 + x**2), **CUR)
    a1.plot([1e-2, 1], [1, 1], **ASS); a1.plot([1, 100], [1, 1e-2], **ASS)
    a1.axvline(1, color="#888888", lw=.8, ls=":")
    a1.set_ylim(1e-3, 2); a1.set_ylabel(r"AR$/K_p$")
    a1.annotate("assíntota de\nbaixa frequência", xy=(.05, 1), xytext=(.02, .08), fontsize=9,
                arrowprops=dict(arrowstyle="-", lw=.7))
    a1.annotate("assíntota de\nalta frequência", xy=(10, .1), xytext=(12, .4), fontsize=9,
                arrowprops=dict(arrowstyle="-", lw=.7))
    a1.annotate("frequência de canto", xy=(1, 1), xytext=(1.6, 1.4), fontsize=9, arrowprops=dict(arrowstyle="-", lw=.7))
    slope_tag(a1, 30, .012, "−1")
    a2.plot(x, np.degrees(np.arctan(-x)), **CUR)
    a2.axhline(-45, color="#888888", lw=.8, ls=(0, (5, 3))); a2.axvline(1, color="#888888", lw=.8, ls=":")
    deg_ticks(a2, [0, -45, -90]); a2.set_ylim(-95, 5)
    fig.suptitle("Figura 17.3 – Diagramas de Bode de um sistema de primeira ordem", fontsize=10)
    save(fig, "cap17_fig17_3_bode_primeira_ordem")


def fig_17_4():
    w = np.logspace(-2, 2, 200)
    fig, a1, a2 = bode_axes(r"$\omega$  (com $K_p = 1$)", ratio=(2.2, 1))
    a1.plot(w, 1 / w, **CUR); a1.axhline(1, color="#888888", lw=.8, ls=(0, (5, 3))); a1.axvline(1, color="#888888", lw=.8, ls=":")
    a1.set_ylim(1e-3, 1e2); a1.set_ylabel(r"AR$/K_p$"); slope_tag(a1, 20, .3, "−1")
    a2.plot(w, np.full_like(w, -90), **CUR); deg_ticks(a2, [0, -90, -180]); a2.set_ylim(-180, 0)
    fig.suptitle("Figura 17.4 – Diagramas de Bode de um processo puramente capacitivo", fontsize=10)
    save(fig, "cap17_fig17_4_bode_capacitivo")


def so(x, z):
    G = 1 / (1 - x**2 + 2j * z * x)
    return np.abs(G), np.degrees(np.unwrap(np.angle(G)))


def fig_17_5():
    x = np.logspace(-2, 2, 600)
    fig, a1, a2 = bode_axes(r"$\tau\,\omega$")
    for z in (0.1, 0.2, 0.5, 0.8, 1.0, 2.0):
        ar, ph = so(x, z)
        a1.plot(x, ar, color=INK, lw=1.6); a2.plot(x, ph, color=INK, lw=1.6)
    a1.plot([1e-2, 1], [1, 1], **ASS); a1.plot([1, 100], [1, 1e-4], **ASS); a1.axvline(1, color="#888888", lw=.8, ls=":")
    a1.set_ylim(1e-3, 8); a1.set_ylabel(r"AR$/K_p$")
    a1.text(1.15, 5.2, r"$\zeta = 0{,}1$", fontsize=9); a1.text(1.15, 2.4, "0,2", fontsize=9)
    a1.annotate(r"$\zeta = 2{,}0$", xy=(.3, .62), xytext=(.03, .05), fontsize=9, arrowprops=dict(arrowstyle="-", lw=.6))
    a1.annotate("1,0", xy=(.5, .8), xytext=(.25, .02), fontsize=9, arrowprops=dict(arrowstyle="-", lw=.6))
    slope_tag(a1, 35, 2e-3, "−2")
    a1.annotate("assíntota de\nalta frequência", xy=(5, .04), xytext=(9, .5), fontsize=9, arrowprops=dict(arrowstyle="-", lw=.7))
    a1.annotate("assíntota de\nbaixa frequência", xy=(.05, 1), xytext=(.012, 2.8), fontsize=9, arrowprops=dict(arrowstyle="-", lw=.7))
    a2.axhline(-90, color="#888888", lw=.8, ls=(0, (5, 3)))
    a2.annotate(r"$\zeta = 0{,}1$", xy=(.9, -43), xytext=(2.5, -30), fontsize=9, arrowprops=dict(arrowstyle="-", lw=.6))
    a2.annotate("0,8", xy=(.3, -28), xytext=(.02, -70), fontsize=9, arrowprops=dict(arrowstyle="-", lw=.6))
    a2.annotate("0,5", xy=(.5, -34), xytext=(.08, -120), fontsize=9, arrowprops=dict(arrowstyle="-", lw=.6))
    deg_ticks(a2, [0, -90, -180]); a2.set_ylim(-185, 5)
    fig.suptitle(r"Figura 17.5 – Diagramas de Bode de um sistema de segunda ordem ($K_p = 1$)", fontsize=10)
    save(fig, "cap17_fig17_5_bode_segunda_ordem")


def fig_17_6():
    w = np.logspace(-2, 2, 400); td = 0.1
    fig, a1, a2 = bode_axes(r"$\omega$  (com $\tau_d = 0{,}1$)", ratio=(1, 1.6))
    a1.plot(w, np.ones_like(w), **CUR); a1.set_ylim(.1, 10); a1.set_ylabel("AR")
    a2.plot(w, -np.degrees(td * w), **CUR); a2.axhline(-180, color="#888888", lw=.8, ls=(0, (5, 3)))
    deg_ticks(a2, [0, -180, -360]); a2.set_ylim(-380, 10)
    fig.suptitle("Figura 17.6 – Diagramas de Bode de um sistema de tempo morto puro", fontsize=10)
    save(fig, "cap17_fig17_6_bode_tempo_morto")


def fig_17_7():
    w = np.logspace(-1, 1, 400)
    G1 = 1 / (2j * w + 1); G2 = 1 / (5j * w + 1)
    fig, a1, a2 = bode_axes(r"$\omega$")
    for G, lab, xy, xt in ((G1, r"$\dfrac{1}{2s+1}$", (2.5, .196), (3.0, .45)),
                           (G2, r"$\dfrac{1}{5s+1}$", (1.0, .196), (.11, .04)),
                           (G1 * G2, r"$\dfrac{1}{(2s+1)(5s+1)}$", (1.5, .042), (.11, .004))):
        a1.plot(w, np.abs(G), **CUR)
        a1.annotate(lab, xy=xy, xytext=xt, fontsize=10, arrowprops=dict(arrowstyle="-", lw=.6))
    a1.plot([.1, .5, 10], [1, 1, .05], **ASS); a1.plot([.1, .2, 10], [1, 1, .02], **ASS)
    a1.plot([.2, .5, 10], [1, .4, .4 / 400], **ASS)
    for x in (.2, .5):
        a1.axvline(x, color="#888888", lw=.8, ls=":"); a2.axvline(x, color="#888888", lw=.8, ls=":")
    a1.set_ylim(.001, 1.3); a1.set_ylabel("AR (ganhos unitários)")
    slope_tag(a1, 6, .14, "−1"); slope_tag(a1, 6, .02, "−1"); slope_tag(a1, 5, .0035, "−2")
    for G in (G1, G2, G1 * G2):
        a2.plot(w, np.degrees(np.unwrap(np.angle(G))), **CUR)
    a2.axhline(-45, color="#888888", lw=.8, ls=(0, (5, 3))); a2.axhline(-90, color="#888888", lw=.8, ls=(0, (5, 3)))
    deg_ticks(a2, [0, -45, -90, -180]); a2.set_ylim(-185, 5)
    a2.set_xticks([.1, .2, .5, 1, 10]); a2.set_xticklabels(["0,1", "0,2", "0,5", "1", "10"])
    fig.suptitle("Figura 17.7 – Diagramas de Bode de duas capacidades em série (Exemplo 17.6)", fontsize=10)
    save(fig, "cap17_fig17_7_bode_duas_capacidades")


def fig_17_8():
    x = np.logspace(-2, 2, 400)
    fig, a1, a2 = bode_axes(r"$\omega\,\tau_I$")
    a1.plot(x, np.sqrt(1 + 1 / x**2), **CUR); a1.plot([1e-2, 1], [100, 1], **ASS); a1.plot([1, 100], [1, 1], **ASS)
    a1.axvline(1, color="#888888", lw=.8, ls=":"); a1.set_ylim(.01, 200); a1.set_ylabel(r"AR$/K_c$"); slope_tag(a1, .05, 8, "−1")
    a2.plot(x, np.degrees(np.arctan(-1 / x)), **CUR); a2.axhline(-45, color="#888888", lw=.8, ls=(0, (5, 3)))
    a2.axvline(1, color="#888888", lw=.8, ls=":"); deg_ticks(a2, [0, -45, -90]); a2.set_ylim(-95, 5)
    fig.suptitle("Figura 17.8 – Diagramas de Bode de um controlador PI", fontsize=10)
    save(fig, "cap17_fig17_8_bode_pi")


def fig_17_9():
    x = np.logspace(-2, 2, 400)
    fig, a1, a2 = bode_axes(r"$\omega\,\tau_D$")
    a1.plot(x, np.sqrt(1 + x**2), **CUR); a1.plot([1e-2, 1], [1, 1], **ASS); a1.plot([1, 100], [1, 100], **ASS)
    a1.axvline(1, color="#888888", lw=.8, ls=":"); a1.set_ylim(.01, 200); a1.set_ylabel(r"AR$/K_c$"); slope_tag(a1, 20, 8, "+1")
    a2.plot(x, np.degrees(np.arctan(x)), **CUR); a2.axhline(45, color="#888888", lw=.8, ls=(0, (5, 3)))
    a2.axvline(1, color="#888888", lw=.8, ls=":"); deg_ticks(a2, [0, 45, 90]); a2.set_ylim(-5, 95)
    fig.suptitle("Figura 17.9 – Diagramas de Bode de um controlador PD", fontsize=10)
    save(fig, "cap17_fig17_9_bode_pd")


def fig_17_10():
    tI, tD = 10.0, 0.1
    w = np.logspace(-3, 3, 500)
    fig, a1, a2 = bode_axes(r"$\omega$  (com $\tau_I = 10$, $\tau_D = 0{,}1$)")
    a1.plot(w, np.sqrt((tD * w - 1 / (tI * w))**2 + 1), **CUR)
    a1.plot([1e-3, 1 / tI], [1 / (tI * 1e-3), 1], **ASS); a1.plot([1 / tI, 1 / tD], [1, 1], **ASS)
    a1.plot([1 / tD, 1e3], [1, tD * 1e3], **ASS)
    for x in (1 / tI, 1 / tD):
        a1.axvline(x, color="#888888", lw=.8, ls=":"); a2.axvline(x, color="#888888", lw=.8, ls=":")
    a1.set_ylim(.01, 300); a1.set_ylabel(r"AR$/K_c$")
    a2.plot(w, np.degrees(np.arctan(tD * w - 1 / (tI * w))), **CUR)
    a2.axhline(0, color="#888888", lw=.8, ls=(0, (5, 3))); deg_ticks(a2, [-90, 0, 90]); a2.set_ylim(-95, 95)
    a2.set_xticks([1 / tI, 1 / tD]); a2.set_xticklabels([r"$1/\tau_I$", r"$1/\tau_D$"])
    fig.suptitle("Figura 17.10 – Diagramas de Bode de um controlador PID", fontsize=10)
    save(fig, "cap17_fig17_10_bode_pid")


# ------------------------------------------------------------------ Exemplo 17.7
def block(ax, x, y, w, h, text, fs=10):
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec=INK, lw=1.5, zorder=4))
    label(ax, x, y, text, ha="center", va="center", fontsize=fs, zorder=5)


def fig_17_11():
    fig, ax = plt.subplots(figsize=(11, 3.4))
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-.4, 15.2); ax.set_ylim(-.6, 3.6)
    y = 2.6
    line(ax, [(0, y), (1.05, y)], lw=1.4); label(ax, 0, y + .15, r"$\bar y_{SP}(s)$", fontsize=10, va="bottom")
    summing(ax, 1.3, y, r=.25)
    label(ax, .95, y + .25, "+", fontsize=11); label(ax, 1.05, y - .65, "−", fontsize=13)
    line(ax, [(1.55, y), (2.3, y)], lw=1.4)
    block(ax, 3.7, y, 2.8, 1.1, r"$G_c = K_c\left(1 + \dfrac{1}{\tau_I s}\right)$")
    line(ax, [(5.1, y), (5.8, y)], lw=1.4)
    block(ax, 7.1, y, 2.6, 1.1, r"$G_f = \dfrac{10}{0{,}1s + 1}$")
    line(ax, [(8.4, y), (9.1, y)], lw=1.4)
    block(ax, 11.0, y, 3.8, 1.1, r"$G_p = \dfrac{5e^{-0{,}2s}}{(2s + 1)(s + 1)}$")
    line(ax, [(12.9, y), (15.0, y)], lw=1.4); label(ax, 15.0, y + .15, r"$\bar y(s)$", fontsize=10, ha="right", va="bottom")
    line(ax, [(14.0, y), (14.0, .4), (9.4, .4)], lw=1.4)
    block(ax, 8.1, .4, 2.6, 1.0, r"$G_m = \dfrac{2}{0{,}5s + 1}$")
    line(ax, [(6.8, .4), (1.3, .4), (1.3, y - .25)], lw=1.4)
    label(ax, 4.0, .55, r"$\bar y_m(s)$", fontsize=10, va="bottom")
    save(fig, "cap17_fig17_11_diagrama_blocos")


def ex177(w, Kc=4.0, tI=0.25):
    parts = {
        r"$\dfrac{1}{2s+1}$": 1 / (2j * w + 1),
        r"$\dfrac{1}{s+1}$": 1 / (1j * w + 1),
        r"$\dfrac{1}{0{,}5s+1}$": 1 / (.5j * w + 1),
        r"$\left(1+\dfrac{1}{\tau_I s}\right)$": 1 + 1 / (tI * 1j * w),
        r"$\dfrac{1}{0{,}1s+1}$": 1 / (.1j * w + 1),
        r"$e^{-0{,}2s}$": np.exp(-.2j * w),
    }
    return parts, 100 * Kc


def fig_17_12():
    w = np.logspace(-2, np.log10(50), 800)
    parts, K = ex177(w)
    corners = [.5, 1, 2, 4, 10]
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(7, 10), sharex=True, gridspec_kw=dict(height_ratios=(1.3, 1)))
    for a in (a1, a2):
        a.set_xscale("log"); a.grid(True, **GRID)
        for c in corners:
            a.axvline(c, color="#888888", lw=.8, ls=":")
    a1.set_yscale("log")
    # assíntotas individuais (ganho unitário)
    for tau in (2, 1, .5, .1):
        a1.plot([1e-2, 1 / tau, 50], [1, 1, 1 / (tau * 50)], **ASS)
    a1.plot([1e-2, 4, 50], [1 / (.25 * 1e-2), 1, 1], **ASS)
    # assíntota global (sem o ganho 100 Kc, como no livro)
    def asy(w_):
        v = np.ones_like(w_, dtype=float)
        for tau in (2, 1, .5, .1):
            v *= np.where(w_ < 1 / tau, 1, 1 / (tau * w_))
        return v * np.where(w_ < 4, 1 / (.25 * w_), 1)
    a1.plot(w, asy(w), **CUR)
    for x, s in ((.15, "−1"), (.7, "−2"), (1.4, "−3"), (2.8, "−4"), (6.3, "−3"), (20, "−4")):
        slope_tag(a1, x, asy(np.array([x], dtype=float))[0] * 2.2, s)
    a1.text(.012, 2e-4, "linha cheia: assíntota global\n(sem o fator $100K_c$)\ntracejadas: assíntotas dos fatores", fontsize=9)
    a1.text(13, 2.2, r"$\left(1+\dfrac{1}{\tau_I s}\right)$", fontsize=9)
    a1.text(13, .25, "demais fatores\n(ganho 1)", fontsize=9)
    a1.set_ylim(1e-5, 200); a1.set_ylabel("AR")
    total = np.ones_like(w, dtype=complex)
    for k, (lab, G) in enumerate(parts.items()):
        ph = np.degrees(np.unwrap(np.angle(G)))
        a2.plot(w, ph, color=f"C{k}", lw=1.5, label=lab)
        total *= G
    a2.plot(w, np.degrees(np.unwrap(np.angle(total))), color=INK, lw=2.4, ls=(0, (6, 3)), label="global")
    for v in (-45, -90, -180, -270):
        a2.axhline(v, color="#bbbbbb", lw=.7)
    deg_ticks(a2, [90, 0, -90, -180, -270, -360]); a2.set_ylim(-400, 95)
    a2.legend(fontsize=8, ncol=2, loc="lower left", framealpha=1)
    a2.set_xlabel(r"$\omega$"); a2.set_ylabel(r"$\phi$")
    a2.set_xticks([.01, .1, .5, 1, 2, 4, 10, 50]); a2.set_xticklabels(["0,01", "0,1", "0,5", "1", "2", "4", "10", "50"])
    fig.suptitle("Figura 17.12 – Diagramas de Bode do sistema do Exemplo 17.7", fontsize=10)
    fig.tight_layout()
    save(fig, "cap17_fig17_12_bode_exemplo_17_7")


# ------------------------------------------------------------------ Nyquist
def nq_axes(ax, lim=1.6, circle=True):
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim)
    ax.add_patch(FancyArrowPatch((-lim, 0), (lim, 0), arrowstyle="-|>", mutation_scale=10, color=INK, lw=1))
    ax.add_patch(FancyArrowPatch((0, -lim), (0, lim), arrowstyle="-|>", mutation_scale=10, color=INK, lw=1))
    if circle:
        ax.add_patch(Circle((0, 0), 1, fill=False, ec="#888888", lw=.9, ls=(0, (4, 3))))
        ax.text(-1.02, .06, "−1", fontsize=8, ha="right"); ax.text(1.03, .06, "+1", fontsize=8)


def nq_curve(ax, G, color=INK, arrow_at=0.35):
    ax.plot(G.real, G.imag, color=color, lw=2)
    k = int(arrow_at * len(G))
    ax.add_patch(FancyArrowPatch((G.real[k], G.imag[k]), (G.real[k + 3], G.imag[k + 3]), arrowstyle="-|>",
                                 mutation_scale=12, color=color, lw=0))


def fig_17_13():
    w = np.logspace(-2, 2, 2000)
    G = 1 / ((1j * w + 1) * (.4j * w + 1)) * np.exp(-.9j * w)
    fig, ax = plt.subplots(figsize=(5, 5))
    nq_axes(ax, 1.4, circle=False)
    m = np.abs(G) > 1e-3
    nq_curve(ax, G[m], arrow_at=.5)
    i = np.argmin(abs(w - 1.2)); p = G[i]
    ax.plot([0, p.real], [0, p.imag], color="C3", lw=1.2, ls=(0, (4, 3))); ax.plot(p.real, p.imag, "o", color="C3")
    ax.text(p.real - .05, p.imag - .08, r"$\omega = \omega_1$", fontsize=10, ha="right", va="top")
    ax.text(p.real / 2 - .12, p.imag / 2, "AR", fontsize=10, color="C3", ha="right")
    ph = np.angle(p); th = np.linspace(0, ph, 50)
    ax.plot(.25 * np.cos(th), .25 * np.sin(th), color="C3", lw=1); ax.text(.3, -.25, r"$\phi$", fontsize=11, color="C3")
    ax.plot(1, 0, "o", color=INK, ms=4); ax.text(1.02, .06, r"$\omega = 0$", fontsize=9)
    ax.text(.04, .06, r"$\omega \to \infty$", fontsize=9)
    ax.text(1.38, -.08, "Re$[G(j\\omega)]$", fontsize=9, ha="right", va="top")
    ax.text(.05, 1.38, "Im$[G(j\\omega)]$", fontsize=9, va="top")
    save(fig, "cap17_fig17_13_forma_nyquist")


def fig_17_14():
    w = np.logspace(-3, 3, 4000)
    fig, axs = plt.subplots(1, 5, figsize=(16, 3.8))
    # (a) primeira ordem
    nq_axes(axs[0]); nq_curve(axs[0], 1 / (1j * w + 1))
    axs[0].plot(1, 0, "o", color=INK, ms=4); axs[0].text(1.05, .12, "A", fontsize=9); axs[0].text(-.25, -.3, "C", fontsize=9)
    # (b) segunda ordem
    nq_axes(axs[1])
    for z, c in ((1.5, INK), (.4, "C3")):
        nq_curve(axs[1], 1 / (1 - w**2 + 2j * z * w), color=c, arrow_at=.55)
    axs[1].text(.3, -.25, r"$\zeta \geq 1$", fontsize=8); axs[1].text(.75, -1.3, r"$\zeta < 1$", fontsize=8, color="C3")
    # (c) terceira ordem
    nq_axes(axs[2]); nq_curve(axs[2], 1 / ((1j * w + 1) * (.5j * w + 1) * (.25j * w + 1)), arrow_at=.55)
    # (d) tempo morto puro
    nq_axes(axs[3]); wd = np.linspace(0, 2 * np.pi * .97, 400); nq_curve(axs[3], np.exp(-1j * wd), arrow_at=.2)
    # (e) capacitivo puro
    nq_axes(axs[4], circle=False)
    axs[4].plot([0, 0], [0, -1.45], color=INK, lw=2.5)
    axs[4].add_patch(FancyArrowPatch((0, -1.0), (0, -.6), arrowstyle="-|>", mutation_scale=12, color=INK, lw=0))
    axs[4].text(.08, -1.4, r"$\omega \to 0$", fontsize=8); axs[4].text(.08, .08, r"$\omega \to \infty$", fontsize=8)
    for ax, t in zip(axs, ("(a) primeira ordem", "(b) segunda ordem", "(c) terceira ordem", "(d) tempo morto puro",
                           "(e) capacitivo puro")):
        ax.set_title(t, fontsize=10)
    for ax in axs[:3]:
        ax.text(1.05, -.2, r"$\omega = 0$", fontsize=8); ax.text(.05, .12, r"$\omega \to \infty$", fontsize=8)
    fig.suptitle("Figura 17.14 – Diagramas de Nyquist de vários sistemas", fontsize=10, y=1.0)
    save(fig, "cap17_fig17_14_nyquist_sistemas")


def fig_17_15():
    w = np.logspace(-3, 3, 4000)
    fig, axs = plt.subplots(1, 4, figsize=(13, 3.8))
    nq_axes(axs[0]); axs[0].plot(1, 0, "o", color=INK, ms=6); axs[0].text(1.05, -.3, r"$K_c$", fontsize=9)
    nq_axes(axs[1]); nq_curve(axs[1], 1 + 1 / (1j * w), arrow_at=.7)
    nq_axes(axs[2]); nq_curve(axs[2], 1 + 1j * w, arrow_at=.5)
    nq_axes(axs[3]); nq_curve(axs[3], 1 + 1 / (1j * w) + 1j * w, arrow_at=.5)
    for ax, t in zip(axs, ("(a) P", "(b) PI", "(c) PD", "(d) PID")):
        ax.set_title(t + r"  ($K_c = 1$)", fontsize=10)
    axs[1].text(1.08, -1.4, r"$\omega \to 0$", fontsize=8); axs[1].text(1.08, -.3, r"$\omega \to \infty$", fontsize=8)
    axs[2].text(1.08, -.2, r"$\omega = 0$", fontsize=8); axs[2].text(1.08, 1.4, r"$\omega \to \infty$", fontsize=8)
    axs[3].text(1.08, -1.4, r"$\omega \to 0$", fontsize=8); axs[3].text(1.08, 1.4, r"$\omega \to \infty$", fontsize=8)
    fig.suptitle("Figura 17.15 – Diagramas de Nyquist de controladores por realimentação", fontsize=10, y=1.0)
    save(fig, "cap17_fig17_15_nyquist_controladores")


if __name__ == "__main__":
    for f in (fig_17_1, fig_17_2, fig_17_3, fig_17_4, fig_17_5, fig_17_6, fig_17_7, fig_17_8, fig_17_9, fig_17_10,
              fig_17_11, fig_17_12, fig_17_13, fig_17_14, fig_17_15):
        f()
    print(sorted(f for f in os.listdir(OUT) if f.startswith("cap17")))
