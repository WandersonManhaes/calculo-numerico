"""Aula 1 - Erros e aritmética de ponto flutuante: confere os exemplos e as questões e gera as figuras."""

import math
from fractions import Fraction as Fr
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def confere(nome, obtido, esperado=True):
    """Mostra o resultado e interrompe se ele não coincidir com o do texto."""
    if isinstance(obtido, float) or isinstance(esperado, float):
        ok = abs(obtido - esperado) <= 1e-9 * max(1, abs(esperado))
    else:
        ok = obtido == esperado
    print(f"{nome}: {'ok' if esperado is True else esperado}")
    assert ok, f"{nome}: obtido {obtido}, esperado {esperado}"


U = 2.0**-53  # unidade de arredondamento da precisão dupla


def relativo(aprox, exato):
    return abs(aprox - exato) / abs(exato)


def algarismos(aprox, exato):
    """Maior p com erro relativo <= 5 * 10^(-p)."""
    p = 0
    while relativo(aprox, exato) <= 5 * 10.0 ** -(p + 1):
        p += 1
    return p


def binario(x, casas=20):
    """Escrita de uma fração não negativa na base 2, com até 'casas' algarismos depois da vírgula."""
    x = Fr(x)
    s, x = f"{int(x):b},", x - int(x)
    while x and casas:
        x *= 2
        s, x, casas = s + str(int(x)), x - int(x), casas - 1
    return s + ("..." if x else "")


MINI = sorted(Fr(m, 4) * Fr(2) ** e for m in (4, 5, 6, 7) for e in range(-1, 3))


def mini(x):
    """Arredonda para o sistema em miniatura (empate: mantissa par)."""
    x = Fr(x)
    return min(MINI, key=lambda n: (abs(n - x), n / Fr(2) ** math.floor(math.log2(n)) * 4 % 2))


def alg4(x):
    """Arredonda para 4 algarismos significativos."""
    return float(f"{x:.3e}")


print("--- Teoria ---")
confere("0,1 na base 2", binario(Fr(1, 10), 13), "0,0001100110011...")
confere("0,375", binario(Fr(3, 8)), "0,011")
confere("miniatura", (len(MINI), MINI[0], MINI[-1]), (16, Fr(1, 2), 7))
confere("epsilon", (np.finfo(float).eps == 2.0**-52, 1 + U == 1, 1 + 2 * U > 1), (True, True, True))
s = np.random.default_rng(1)
confere("Teorema 1", all(abs(Fr(float(a)) - a) <= Fr(U) * a for a in (Fr(int(p), int(q)) for p, q in s.integers(1, 10**9, (2000, 2)))))
confere("operações (1)", all(abs(Fr(a * b) - Fr(a) * Fr(b)) <= Fr(U) * Fr(a) * Fr(b) and abs(Fr(a - b) - Fr(a) + Fr(b)) <= Fr(U) * abs(Fr(a) - Fr(b))
                             for a, b in s.random((2000, 2))))
confere("cancelamento", round(1.23457 - 1.23421, 5), 0.00036)

print("\n--- Exemplos ---")
confere("1", (algarismos(22 / 7, math.pi), algarismos(355 / 113, math.pi)), (4, 7))
confere("1, erros", [f"{e:.1e}" for e in (relativo(22 / 7, math.pi), 355 / 113 - math.pi, relativo(355 / 113, math.pi))], ["4.0e-04", "2.7e-07", "8.5e-08"])
confere("2", binario(Fr("13.625")), "1101,101")
confere("3", (mini("2.6"), mini("2.2"), 1e16 + 1 == 1e16), (Fr(5, 2), 2, True))
confere("4", (0.1 + 0.2, 0.1 + 0.2 == 0.3, math.isclose(0.1 + 0.2, 0.3)), (0.30000000000000004, False, True))
b = -1e8
raiz = math.sqrt(b * b - 4)
q = -(b - raiz) / 2
confere("5", (f"{(-b - raiz) / 2:.2e}", 1 / q), ("7.45e-09", 1e-8))
x = 1e12
direta, segura = math.sqrt(x + 1) - math.sqrt(x), 1 / (math.sqrt(x + 1) + math.sqrt(x))
confere("6", (f"{direta:.8e}", f"{segura:.8e}", algarismos(direta, segura)), ("5.00003807e-07", "5.00000000e-07", 5))
x = 1e-8
confere("7", ((1 - math.cos(x)) / x**2, 2 * math.sin(x / 2) ** 2 / x**2), (0.0, 0.5))


def serie_exp(x):
    soma = termo = 1.0
    k = maior = 0
    while abs(termo) > 1e-30:
        k += 1
        termo *= x / k
        soma += termo
        maior = max(maior, abs(termo))
    return soma, maior


ruim, maior = serie_exp(-20)
print(f"  série: {ruim:.3e}   correto: {math.exp(-20):.3e}")
confere("8", (algarismos(ruim, math.exp(-20)), f"{maior:.1e}", f"{math.exp(-20):.2e}"), (0, "4.3e+07", "2.06e-09"))
confere("8, invertendo", algarismos(1 / serie_exp(20)[0], math.exp(-20)) >= 14)
t = 1 / np.arange(1, 10**6 + 1, dtype=np.float32)
exato = math.fsum(1 / k for k in range(1, 10**6 + 1))
desce, sobe = (float(np.cumsum(v, dtype=np.float32)[-1]) for v in (t, t[::-1]))
confere("9", (round(exato, 6), round(desce, 3), round(sobe, 4)), (14.392727, 14.357, 14.3927))
corte = Fr(1, 10) - Fr(2**23 // 10, 2**23)
confere("10", (f"{float(corte):.1e}", round(float(corte * 36 * 10**5), 2), 1700 * 0.34 > 500), ("9.5e-08", 0.34, True))

print("\n--- Questões ---")
confere("2", (round(100 * relativo(0.005, 0.00512), 1), round(100 * relativo(2500100, 2500000), 3)), (2.3, 0.004))
confere("3", (binario(Fr("0.6875")), binario(Fr("19.25")), binario(Fr(1, 3), 6)), ("0,1011", "10011,01", "0,010101..."))
d = Fr("0.4")
confere("4", (mini("5.4"), mini(mini(4 + d) + d), mini(d + d), mini(4 + mini(d + d))), (5, 4, Fr(3, 4), 5))
r = alg4(math.sqrt(80**2 - 4))
usual, boa, menor = alg4(alg4(80 - r) / 2), alg4(1 / alg4(alg4(80 + r) / 2)), 40 - math.sqrt(1599)
confere("6", (r, usual, boa, round(100 * relativo(usual, menor)), round(100 * relativo(boa, menor), 2)), (79.97, 0.015, 0.0125, 20, 0.02))
h = (3 * U) ** (1 / 3)
confere("7", (f"{h:.1e}", f"{h * h / 6 + U / h:.1e}"), ("6.9e-06", "2.4e-11"))
x = 0
for _ in range(10):
    x = x + 0.1
confere("8, dez parcelas", x, 0.9999999999999999)
confere("9", ((1e16 + 1) - 1e16, (1e16 - 1e16) + 1, 2**53 < 10**16 < 2**54), (0.0, 1.0, True))
confere("11", all(Fr(a - b) == Fr(a) - Fr(b) for b, k in s.random((2000, 2)) for a in [min(b * (1 + k), 2 * b)]))
confere("12", round(U * math.exp(40) / math.sqrt(40 * math.pi), 1), 2.3)

AZUL, VERM, VERDE = "tab:blue", "tab:red", "tab:green"
fig1, ax = plt.subplots(figsize=(11, 1.9))
ax.axhline(0, color="black", lw=1)
for e, cor in zip(range(-1, 3), (VERDE, AZUL, VERM, "tab:purple")):
    p = [float(Fr(m, 4) * Fr(2) ** e) for m in (4, 5, 6, 7)]
    ax.plot(p, [0] * 4, "|", ms=26, mew=2.5, color=cor)
    ax.text(sum(p) / 4, 0.55, f"E = {e}", color=cor, ha="center", fontsize=11)
ax.set(xlim=(-0.1, 7.4), ylim=(-0.6, 0.95), yticks=[], xticks=[0, 0.5, 1, 2, 3, 4, 5, 6, 7])
ax.set_xticklabels(["0", "0,5", *"1234567"])
for lado in ("top", "left", "right", "bottom"):
    ax.spines[lado].set_visible(False)
fig1.tight_layout()

x = np.linspace(-4e-8, 4e-8, 4000)
x = x[x != 0]
fig2, ax = plt.subplots(figsize=(10, 4.2))
ax.plot(x * 1e8, (1 - np.cos(x)) / x**2, color=VERM, lw=1, label=r"$(1-\cos x)/x^2$")
ax.plot(x * 1e8, 2 * np.sin(x / 2) ** 2 / x**2, color=AZUL, lw=2.5, label=r"$2\,\mathrm{sen}^2(x/2)/x^2$")
ax.set(xlabel=r"$x$ (em unidades de $10^{-8}$)", ylabel="valor calculado", ylim=(-0.05, 1.1))
ax.legend(loc="upper right", fontsize=11)
fig2.tight_layout()

h = 10.0 ** np.arange(-16, 0.01, 0.1)
erro = np.abs((np.exp(1 + h) - math.e) / h - math.e)
melhor = 2 * math.sqrt(U)
fig3, ax = plt.subplots(figsize=(10, 4.8))
ax.loglog(h, erro, ".", color="0.35", label="erro observado")
ax.loglog(h, math.e * h / 2, color=AZUL, lw=2, label="truncamento: diminui com h")
ax.loglog(h, 2 * U * math.e / h, color=VERM, lw=2, label="arredondamento: cresce quando h diminui")
ax.axvline(melhor, color=VERDE, ls="--", label=r"$h^*\approx2\cdot10^{-8}$")
ax.set(xlabel="passo h", ylabel="erro", ylim=(1e-11, 50))
ax.legend(fontsize=10, loc="lower left")
fig3.tight_layout()
confere("figura 3: o melhor passo observado", 1e-9 < h[np.argmin(erro)] < 1e-7)

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
plt.show()
