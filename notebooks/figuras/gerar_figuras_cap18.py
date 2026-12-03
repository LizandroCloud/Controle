"""Figuras do capítulo 18 (Stephanopoulos, 1984, cap. 18: projeto de sistemas de controle por realimentação
usando técnicas de resposta em frequência), redesenhadas.

As curvas são calculadas a partir das funções de transferência do texto. As Figuras 18.4 e 18.8 do livro são
esboços qualitativos; aqui a 18.4 continua qualitativa e a 18.8 usa uma função de transferência real que
apresenta estabilidade condicional.

Uso:  python gerar_figuras_cap18.py <pasta_de_saida>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_figuras import INK, label, line, summing  # noqa: E402
from matplotlib.patches import Circle, Rectangle, Arc  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy import signal  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
os.makedirs(OUT, exist_ok=True)
GRID = dict(color="#cccccc", lw=.6)
DASH = dict(color="#777777", lw=1, ls=(0, (5, 3)))


def save(fig, name):
    fig.savefig(f"{OUT}/{name}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def block(ax, x, y, w, h, text, fs=10):
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec=INK, lw=1.3, zorder=5))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, zorder=6)


def deg_ticks(ax, ticks):
    ax.set_yticks(ticks)
    ax.set_yticklabels([f"{t:g}°" for t in ticks])


def G181(w, Kc=1.0, td=0.1, tp=0.5):
    """G_OL da Figura 18.1: Kc e^{-td s}/(tp s + 1) em s = jw."""
    s = 1j * w
    return Kc * np.exp(-td * s) / (tp * s + 1)


def phase(G):
    return np.degrees(np.unwrap(np.angle(G)))


# ------------------------------------------------------------------ 18.1
def loop_diagram(ax, y0, ysp, eps, ym, open_loop):
    y = y0 + 2.2
    x0 = -2.4 if eps else 0
    line(ax, [(x0, y), (1.05, y)], lw=1.4); label(ax, x0, y + .15, ysp, fontsize=10, va="bottom")
    summing(ax, 1.3, y, r=.25)
    label(ax, .95, y + .25, "+", fontsize=11); label(ax, 1.42, y - .62, "−", fontsize=13)
    line(ax, [(1.55, y), (3.0, y)], lw=1.4)
    if eps:
        label(ax, 1.6, y + .15, eps, fontsize=8, va="bottom")
    block(ax, 3.8, y, 1.6, 1.0, r"$G_c = K_c$")
    line(ax, [(4.6, y), (5.3, y)], lw=1.4)
    block(ax, 6.0, y, 1.4, 1.0, r"$G_f = 1$")
    line(ax, [(6.7, y), (7.5, y)], lw=1.4)
    block(ax, 9.0, y, 3.0, 1.15, r"$G_p = \dfrac{e^{-0{,}1s}}{0{,}5s + 1}$")
    line(ax, [(10.5, y), (12.6, y)], lw=1.4); label(ax, 12.6, y + .15, r"$\bar y(s)$" if not eps else r"$y$",
                                                    fontsize=10, ha="right", va="bottom")
    line(ax, [(11.8, y), (11.8, y0), (7.4, y0)], lw=1.4)
    block(ax, 6.7, y0, 1.4, 1.0, r"$G_m = 1$")
    if open_loop:
        line(ax, [(6.0, y0), (1.3, y0), (1.3, y0 + .75)], arrow=False, lw=1.4)
        ax.text(1.3, y0 + .95, "≈", fontsize=16, ha="center", va="center", rotation=90)
        ax.plot([1.3, 1.3], [y0 + 1.25, y - .25], color=INK, lw=1.4)
    else:
        line(ax, [(6.0, y0), (1.3, y0), (1.3, y - .25)], lw=1.4)
    label(ax, 3.0, y0 + .12, ym, fontsize=10, va="bottom")


def fig_18_1():
    fig, ax = plt.subplots(figsize=(10, 3.1))
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-.3, 12.9); ax.set_ylim(-.7, 3.3)
    loop_diagram(ax, 0, r"$\bar y_{SP}(s)$", None, r"$\bar y_m(s)$", open_loop=False)
    save(fig, "cap18_fig18_1_malha_fechada")


def fig_18_2():
    w = np.logspace(-0.3, np.log10(60), 800)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.6, 6.2), sharex=True, gridspec_kw=dict(height_ratios=(1.3, 1)))
    for a in (a1, a2):
        a.set_xscale("log"); a.grid(True, **GRID)
    a1.set_yscale("log")
    wco = 16.887
    for Kc, cor, txt in ((4.0, "C0", r"$K_c = 4 < 8{,}5$"), (8.5, INK, r"$K_c = 8{,}5$"), (17.0, "C3", r"$K_c = 17 > 8{,}5$")):
        G = G181(w, Kc)
        a1.plot(w, abs(G), color=cor, lw=2, label=txt)
    a1.axhline(1, **DASH); a1.axvline(wco, **DASH)
    a1.plot(wco, 1, "o", color=INK, ms=6)
    a1.set_ylabel("AR"); a1.legend(fontsize=9, loc="lower left")
    a2.plot(w, phase(G181(w)), color=INK, lw=2)
    a2.axhline(-180, **DASH); a2.axvline(wco, **DASH); a2.plot(wco, -180, "o", color=INK, ms=6)
    a2.set_ylim(-300, 5); deg_ticks(a2, [0, -90, -180, -270])
    a2.set_ylabel(r"$\phi$"); a2.set_xlabel(r"$\omega$, rad/min")
    a2.text(wco * 1.06, -120, r"$\omega_{CO} \approx 17$ rad/min", fontsize=9)
    save(fig, "cap18_fig18_2_bode_malha_aberta")


def fig_18_3():
    fig, axs = plt.subplots(2, 1, figsize=(11.5, 6.4))
    for ax in axs:
        ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-2.6, 12.9); ax.set_ylim(-.9, 3.3)
    loop_diagram(axs[0], 0, r"$y_{SP} = \sin(17t)$", r"$\varepsilon = \sin(17t)$", r"$y_m = -\sin(17t)$", True)
    loop_diagram(axs[1], 0, r"$y_{SP} = 0$", r"$\varepsilon = \sin(17t)$", r"$y_m = -\sin(17t)$", False)
    axs[0].set_title("(a) malha aberta com entrada senoidal no set point", fontsize=10, y=-.08)
    axs[1].set_title("(b) malha fechada com oscilação sustentada (entrada nula)", fontsize=10, y=-.08)
    save(fig, "cap18_fig18_3_malha_aberta_fechada")


def fig_18_4():
    x = np.linspace(0, 1, 400)
    AR = 1 + .55 * np.exp(-((x - .38) / .13)**2) - 1.6 * np.clip(x - .45, 0, None)**1.3 * 2.2
    ph = -60 - 170 * x + 75 * np.exp(-((x - .78) / .1)**2) - 40 * np.exp(-((x - .55) / .1)**2)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.2))
    a1.plot(x, AR, color=INK, lw=2); a1.axhline(1, **DASH)
    a1.set_yticks([1]); a1.set_yticklabels(["1,0"]); a1.set_ylim(0, 1.8)
    a2.plot(x, ph, color=INK, lw=2); a2.axhline(-180, **DASH)
    a2.set_yticks([0, -180]); a2.set_yticklabels(["0°", "−180°"]); a2.set_ylim(-280, 10)
    for a, t, yl in ((a1, "(a)", "AR"), (a2, "(b)", r"$\phi$")):
        a.set_xticks([]); a.set_xlabel(r"$\omega$  (escala log)"); a.set_ylabel(yl); a.set_title(t, fontsize=10)
        for s in ("top", "right"):
            a.spines[s].set_visible(False)
    fig.tight_layout()
    save(fig, "cap18_fig18_4_bode_nao_monotonico")


def fig_18_5():
    w = np.logspace(0, np.log10(40), 600)
    Kc = 4.0
    G = G181(w, Kc)
    AR, ph = abs(G), phase(G)
    wco = 16.887; M = np.interp(wco, w, AR)
    w1 = np.sqrt(Kc**2 - 1) / .5; ph1 = np.interp(w1, w, ph)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.4, 6.2), sharex=True)
    for a in (a1, a2):
        a.set_xscale("log"); a.grid(True, **GRID)
    a1.set_yscale("log")
    a1.plot(w, AR, color=INK, lw=2); a1.axhline(1, **DASH); a1.axhline(M, **DASH)
    a1.axvline(w1, **DASH); a1.axvline(wco, **DASH)
    a1.annotate("", xy=(wco * 1.05, M), xytext=(wco * 1.05, 1), arrowprops=dict(arrowstyle="<|-|>", lw=1.2))
    a1.text(wco * 1.12, np.sqrt(M), "margem de ganho = 1/M", fontsize=9, ha="left", va="center")
    a1.set_yticks([M, 1, 4]); a1.set_yticklabels(["M", "1,0", "4"]); a1.minorticks_off()
    a1.set_ylabel("AR")
    a2.plot(w, ph, color=INK, lw=2); a2.axhline(-180, **DASH); a2.axhline(ph1, **DASH)
    a2.axvline(w1, **DASH); a2.axvline(wco, **DASH)
    a2.annotate("", xy=(w1 * 1.08, -180), xytext=(w1 * 1.08, ph1), arrowprops=dict(arrowstyle="<|-|>", lw=1.2))
    a2.text(w1 * 1.15, (ph1 - 180) / 2, "margem\nde fase", fontsize=9, va="center")
    a2.set_yticks([0, ph1, -180, -270]); a2.set_yticklabels(["0°", r"$\phi_{(1)}$", "−180°", "−270°"])
    a2.set_ylim(-280, 5)
    a2.set_ylabel(r"$\phi$"); a2.set_xlabel(r"$\omega$")
    a2.set_xticks([w1, wco]); a2.set_xticklabels([r"$\omega$ (AR = 1)", r"$\omega_{CO}$"]); a2.minorticks_off()
    save(fig, "cap18_fig18_5_margens_ganho_fase")


# ------------------------------------------------------------------ 18.3
def resposta_pid(Kc, tI, tD, carga=False, t=None):
    """Malha do Ex. 18.4: Gp = 1/((5s+1)(2s+1)), Gm = 1/(10s+1), Gf = 1, PID ideal; carga com Gd = Gp."""
    Np, Dp = [1.0], np.polymul([5, 1], [2, 1])
    Nm, Dm = [1.0], [10, 1]
    Nc, Dc = Kc * np.array([tI * tD, tI, 1.0]), [tI, 0]
    den = np.polyadd(np.polymul(np.polymul(Dc, Dp), Dm), np.polymul(np.polymul(Nc, Np), Nm))
    num = np.polymul(np.polymul(Dc, Np), Dm) if carga else np.polymul(np.polymul(Nc, Np), Dm)
    t = np.linspace(0, 80, 2000) if t is None else t
    _, y = signal.step(signal.TransferFunction(num, den), T=t)
    return t, y


def fig_18_6():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.4, 6.4))
    for a, carga, tt in ((a1, False, "(a) degrau no set point"), (a2, True, "(b) degrau na carga")):
        for (Kc, tI, tD), est, txt in (((10.9, 5.85, .89), dict(color=INK, lw=2), "C-C"),
                                        ((7.4, 7.57, 1.89), dict(color="C3", lw=2, ls="--"), "Z-N")):
            t, y = resposta_pid(Kc, tI, tD, carga)
            a.plot(t, y, label=txt, **est)
        if not carga:
            a.axhline(1, **DASH)
        a.axhline(0, color=INK, lw=.6)
        a.set_title(tt, fontsize=10); a.set_ylabel("y"); a.legend(fontsize=9); a.grid(True, **GRID)
        for s in ("top", "right"):
            a.spines[s].set_visible(False)
    a2.set_xlabel("tempo, min")
    fig.tight_layout()
    save(fig, "cap18_fig18_6_respostas_zn_cc")


# ------------------------------------------------------------------ 18.4
def nq_axes(ax, lim):
    ax.axhline(0, color=INK, lw=.8); ax.axvline(0, color=INK, lw=.8)
    ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xlim(lim[0], lim[1]); ax.set_ylim(lim[2], lim[3])


def arrow_on(ax, G, frac, color, lw=1.5):
    arco = np.concatenate([[0], np.cumsum(np.abs(np.diff(G)))])
    k = int(np.clip(np.searchsorted(arco, frac * arco[-1]), 1, len(G) - 2))
    ax.annotate("", xy=(G.real[k + 1], G.imag[k + 1]), xytext=(G.real[k - 1], G.imag[k - 1]),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=16))


def nq_both(ax, G, color, frac=(.2, .55)):
    ax.plot(G.real, G.imag, color=color, lw=2)
    ax.plot(G.real, -G.imag, color=color, lw=1.2, ls="--")
    arrow_on(ax, G, frac[0], color)
    arrow_on(ax, np.conj(G)[::-1], frac[1], color, lw=1.2)


def fig_18_7():
    w = np.logspace(-3, 3, 6000)
    G = 1 / ((1j * w + 1) * (2j * w + 1) * (4j * w + 1))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 5.2))
    nq_axes(a1, (-14, 54, -34, 34))
    nq_both(a1, 50 * G, "C3")
    a1.plot(-1, 0, "o", color=INK, ms=5); a1.text(-2, 1.5, "(−1, 0)", fontsize=9, ha="right")
    a1.text(50.5, 1.2, "50", fontsize=9); a1.text(51, -3.5, r"$\omega = 0$", fontsize=8)
    a1.text(25, -31, r"B ($K_c = 50$)  –  $\omega$ crescente de 0 a $+\infty$", fontsize=9, ha="center", color="C3")
    a1.set_title("(a) curva B em escala completa", fontsize=10)
    nq_axes(a2, (-3.2, 1.4, -2.3, 2.3))
    nq_both(a2, 50 * G, "C3", frac=(.75, .2)); nq_both(a2, G, "C0", frac=(.25, .7))
    a2.add_patch(Circle((0, 0), 1, fill=False, ls=":", ec="#999999"))
    a2.plot(-1, 0, "o", color=INK, ms=6); a2.text(-1.05, .12, "(−1, 0)", fontsize=9, ha="right")
    a2.text(1.02, -.18, r"$\omega = 0$", fontsize=8); a2.text(.6, -.75, r"A ($K_c = 1$)", fontsize=9, color="C0")
    a2.text(-2.9, -1.9, r"B ($K_c = 50$)", fontsize=9, color="C3")
    a2.text(.05, .12, r"$\omega = \pm\infty$", fontsize=8)
    a2.set_title("(b) ampliação perto da origem", fontsize=10)
    fig.text(.5, .02, "linha cheia: $0 \\leq \\omega < +\\infty$;   tracejada: $-\\infty < \\omega \\leq 0$ (imagem espelhada)",
             ha="center", fontsize=9)
    save(fig, "cap18_fig18_7_nyquist_terceira_ordem")


def G_cond(w):
    """Função de transferência com estabilidade condicional: (0,1s+1)^2/(s+1)^3."""
    s = 1j * w
    return (0.1 * s + 1)**2 / (s + 1)**3


def fig_18_8():
    w = np.logspace(-3, 4, 20000)
    G = G_cond(w)
    ph = phase(G)
    idx = np.where(np.diff(np.sign(ph + 180)))[0]
    pA, pB = abs(G[idx[0]]), abs(G[idx[1]])               # cruzamentos de −180°: A (mais longe) e B
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.4))
    casos = ((1.5 / pB, "(a) $K_c$ = %.0f: (−1, 0) à direita de B – estável"),
             (np.sqrt(1 / (pA * pB)), "(b) $K_c$ = %.0f: (−1, 0) entre A e B – instável"),
             (0.5 / pA, "(c) $K_c$ = %.0f: (−1, 0) à esquerda de A – estável"))
    for ax, (K, tt) in zip(axs, casos):
        GK = K * G
        xa, xb = -K * pA, -K * pB
        L = max(1.3, 1.25 * abs(xa))
        nq_axes(ax, (-L, .45 * L, -.25 * L, .25 * L))
        ax.set_aspect("auto")
        nq_both(ax, GK, INK, frac=(.93, .07))
        ax.plot([xa, xb], [0, 0], "o", color="#666666", ms=4)
        ax.text(xa, -.03 * L, "A", fontsize=9, ha="center", va="top"); ax.text(xb, .025 * L, "B", fontsize=9, ha="center")
        ax.plot(-1, 0, "o", color="C3", ms=6); ax.text(-1, .035 * L, "(−1, 0)", fontsize=9, color="C3", ha="center")
        ax.set_title(tt % K, fontsize=9)
    fig.suptitle(r"$G_{OL} = K_c\,(0{,}1s+1)^2/(s+1)^3$ (ampliação perto da origem; escala vertical exagerada)", fontsize=10, y=1.01)
    save(fig, "cap18_fig18_8_estabilidade_condicional")


def fig_18_9():
    w = np.logspace(-2, np.log10(30), 6000)
    Kc = 4.0
    G = G181(w, Kc)
    w1 = np.sqrt(Kc**2 - 1) / .5
    wco = 16.887
    A = G181(w1, Kc); B = G181(wco, Kc)
    fig, ax = plt.subplots(figsize=(6, 6))
    nq_axes(ax, (-1.6, 4.4, -3.0, 1.6))
    ax.plot(G.real, G.imag, color=INK, lw=2); arrow_on(ax, G, .2, INK)
    ax.add_patch(Circle((0, 0), 1, fill=False, ls="--", ec="#888888"))
    ax.text(.55, .95, "círculo unitário", fontsize=8, color="#666666")
    ax.plot([0, A.real * 1.6], [0, A.imag * 1.6], ls="--", color="#888888", lw=1)
    ax.plot(A.real, A.imag, "o", color="C0", ms=6); ax.text(A.real - .12, A.imag - .12, "A", fontsize=10, ha="right", va="top")
    ax.plot(B.real, B.imag, "o", color="C3", ms=6); ax.text(B.real - .05, -.08, "B", fontsize=10, ha="right", va="top")
    ax.annotate("", xy=(B.real, .45), xytext=(0, .45), arrowprops=dict(arrowstyle="<|-|>", lw=1, color="C3"))
    ax.text(B.real / 2, .5, "M", fontsize=10, color="C3", ha="center", va="bottom")
    th = np.degrees(np.angle(A))
    ax.add_patch(Arc((0, 0), 1.5, 1.5, theta1=180, theta2=360 + th, color="C0", lw=1.3))
    ax.text(-1.05, -.55, r"$\phi_{PM}$", fontsize=11, color="C0", ha="right")
    ax.text(4.0, -.2, r"$\omega = 0$", fontsize=8)
    ax.set_title(r"$G_{OL} = 4e^{-0{,}1s}/(0{,}5s+1)$", fontsize=10)
    save(fig, "cap18_fig18_9_margens_nyquist")


if __name__ == "__main__":
    for f in (fig_18_1, fig_18_2, fig_18_3, fig_18_4, fig_18_5, fig_18_6, fig_18_7, fig_18_8, fig_18_9):
        f()
    print(sorted(f for f in os.listdir(OUT) if f.startswith("cap18")))
