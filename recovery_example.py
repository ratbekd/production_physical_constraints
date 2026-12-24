"""Online Resource 2. Numbers in the examples of "Production under Physical Constraints".
Standard library only. Run: python3 recovery_example.py"""
from math import sqrt, inf

def bisect(g, lo, hi, n=200):
    """Root of an increasing function g on [lo, hi]."""
    for _ in range(n):
        mid = (lo + hi) / 2
        if g(mid) > 0: hi = mid
        else: lo = mid
    return (lo + hi) / 2

def golden_max(g, lo, hi, n=200):
    """Maximum of a concave function g on [lo, hi]."""
    k = (sqrt(5) - 1) / 2
    for _ in range(n):
        a, b = hi - k * (hi - lo), lo + k * (hi - lo)
        if g(a) < g(b): lo = a
        else: hi = b
    x = (lo + hi) / 2
    return x, g(x)

# Plant with one scarce material: capacities 25 + v and 100 - 2v
y0 = 100 / sqrt(2)
cap = lambda v: (25 + v, 100 - 2 * v)
upper = lambda a: golden_max(lambda v: min(*cap(v), y0 * (a * cap(v)[0] + (1 - a) * cap(v)[1]) / 100), 0, 50)[1]
print("Plant with one scarce material")
print("  ceiling            %.4f" % golden_max(lambda v: min(cap(v)), 0, 50)[1])
print("  lower bound        %.4f" % golden_max(lambda v: y0 * min(cap(v)) / 100, 0, 50)[1])
print("  upper, output only %.4f" % max(upper(i / 1000) for i in range(1001)))
print("  upper, shares 1/2  %.4f" % upper(0.5))
g = y0 / 0.9 / 100  # largest value of a unit of capacity if efficiency is at least 0.9; the best plan has v <= 25
print("  upper, efficiency of at least 0.9 %.4f" %
      golden_max(lambda v: min(*cap(v), g * max(cap(v))), 0, 25)[1])
v, h = golden_max(lambda v: 1 / sqrt(cap(v)[0] ** -2 + (cap(v)[1] + 1e-12) ** -2), 0, 50)
print("  technology H       metal capacity = %.4f, output = %.4f, accounting output = %.4f" % (25 + v, h, 50 / sqrt(2)))

# The same plant observed twice: output 100/sqrt(2) at (100, 100) and 60 at (75, 100)
plan = lambda x: (x, 150 - 2 * x)                      # capacities as a function of metal capacity
obs = (((100, 100), y0), ((75, 100), 60.0))
b1 = (y0 - 60) / 25; b2 = y0 / 100 - b1                # prices at which both operations break even
guaranteed = lambda Q: min(0.8 * Q[0], y0 / 100 * Q[1], b1 * Q[0] + b2 * Q[1])
def projection(k, a, Q): return obs[k][1] * (a * Q[0] / obs[k][0][0] + (1 - a) * Q[1] / obs[k][0][1])
def upper2(a1, a2): return golden_max(lambda x: min(*plan(x), projection(0, a1, plan(x)), projection(1, a2, plan(x))), 25, 75)[1]
a1max = (1 - 60 / y0) / 0.25; a2min = 3 * (y0 / 60 - 1)  # elasticities of metal permitted by the outputs
grid = [i / 60 for i in range(61)]
print("  two observations: lower %.4f, upper %.4f, upper with elasticities %.4f" %
      (golden_max(lambda x: guaranteed(plan(x)), 25, 75)[1],
       max(upper2(a1max * i, a2min + (1 - a2min) * j) for i in grid for j in grid), upper2(0.5, 0.64)))

# Recovery saves exergy: metal takes 2 units of exergy to prepare, supply is 100
x, h = golden_max(lambda x: 1 / sqrt(x ** -2 + (100 - 2 * x) ** -2), 1, 49)
print("Recovery saves exergy: accounting %.4f; production Q1 = %.2f, W = %.2f, output %.4f" %
      (100 / 3 / sqrt(2), x, 100 - 2 * x, h))

# Production plan recovers less of the scarcest material below the candidate supply
g0 = (1.0, 1.01); k0 = (0.9, 0.01)
K0 = lambda j, q: k0[j] * q * (g0[j] + q) / (g0[j] - q)
dK = lambda j, q: k0[j] * (2 * g0[j] ** 2 / (g0[j] - q) ** 2 - 1)
def rec(s, j):
    g = lambda q: dK(j, q) - (s / (g0[j] + q)) ** 2
    return 0.0 if g(0) >= 0 else bisect(g, 0, g0[j] * (1 - 1e-12))
e0 = 1.02 + K0(0, 0.02) + K0(1, 0.01)
s0 = bisect(lambda s: s + K0(0, rec(s, 0)) + K0(1, rec(s, 1)) - e0, 1e-9, e0)
out = lambda *Q: 1 / sum(1 / z for z in Q)
print("Below the candidate supply: candidate ceiling %.4f, marginal cost %.3f" % (1 + bisect(lambda q: dK(0, q) - 1, 0, 0.9), dK(0, 0.02)))
print("  accounting q = 0.0200 0.0100, output %.4f; production q = %.4f %.4f, W = %.4f, output %.4f" %
      (out(1.02, 1.02, 1.02), rec(s0, 0), rec(s0, 1), s0, out(1 + rec(s0, 0), 1.01 + rec(s0, 1), s0)))

# Metals recovered together: x units of scrap raise both metal capacities
def ces2(*Q): return sum(z ** -2 for z in Q) ** -0.5
joint = lambda x: (25 + x, 30 + x, 100 - 1.5 * x)
x, h = golden_max(lambda x: ces2(*joint(x)), 0, 66)
print("Metals recovered together: benefit at accounting plan %.3f, cost 1.5" % (1 + (55 / 60) ** 3))
print("  accounting x = 30, output %.4f; production x = %.2f, Q = %.2f %.2f %.2f, output %.4f, gain %.2f%%" %
      (ces2(*joint(30)), x, *joint(x), h, 100 * (h / ces2(*joint(30)) - 1)))
excess = lambda x: 1 + ((1 + x) / (10 + x)) ** 3 - 1.05 - 0.005 * x   # benefit minus cost at the accounting plan
print("  plans agree at x, exergy supply:", ", ".join("%.2f, %.2f" % (x, 1 + 2.05 * x + 0.0025 * x * x)
      for x in (bisect(excess, 0, 50), bisect(lambda x: -excess(x), 50, 200))))

# Two materials
f = (0.5, 1.0); m = (1.0, 2.0)
C = lambda j, q: q * (f[j] + q) / (f[j] - q)
dC = lambda j, q: 2 * f[j] ** 2 / (f[j] - q) ** 2 - 1
def ces(Q, rho):
    k = min(Q)
    return k * sum((x / k) ** -rho for x in Q) ** (-1 / rho) if k > 0 else 0.0
def capacities(q, e): return (m[0] + 2 * q[0], m[1] + 2 * q[1], e - C(0, q[0]) - C(1, q[1]))
def accounting(e):
    A = bisect(lambda a: a + sum(C(j, max(a - m[j], 0) / 2) for j in (0, 1)) - e, 0, 2 - 1e-12)
    return tuple(max(A - m[j], 0) / 2 for j in (0, 1)), A
def recovery(s, j, rho):
    g = lambda q: dC(j, q) - 2 * (s / (m[j] + 2 * q)) ** (1 + rho)
    return 0.0 if g(0) >= 0 else bisect(g, 0, f[j] * (1 - 1e-12))
def required(s, rho): return s + sum(C(j, recovery(s, j, rho)) for j in (0, 1))
def production(e, rho):
    s = bisect(lambda s: required(s, rho) - e, 1e-9, e)
    return tuple(recovery(s, j, rho) for j in (0, 1))

print("Entry (rho = 1): %.4f %.4f" % (required(1 / sqrt(2), 1), required(sqrt(2), 1)))
e = 3; qA, A = accounting(e); qP = production(e, 1)
qR = (golden_max(lambda q: ces(capacities((q, 0), e), 1), 0, 0.33)[0], 0.0)
YA = ces(capacities(qA, e), 1)
for name, q in (("Accounting", qA), ("Restricted", qR), ("Production", qP)):
    Q = capacities(q, e)
    print("  %-10s r = %.2f%% %.2f%%  Q = %.4f %.4f %.4f  output %.4f" %
          (name, *(100 * q[j] / (f[j] + q[j]) for j in (0, 1)), *Q, ces(Q, 1)))
QA, QP = capacities(qA, e), capacities(qP, e); YP, YR = ces(QP, 1), ces(capacities(qR, e), 1)
print("  output gain %.2f%%, change in smallest limit %.2f%%, share of gain from first step %.3f" %
      (100 * (YP / YA - 1), 100 * (min(QP) / A - 1), (YR - YA) / (YP - YA)))
print("  marginal benefit and cost at accounting plan: %.3f %.3f; %.3f %.3f" %
      (2 * (QA[2] / QA[0]) ** 2, dC(0, qA[0]), 2 * (QA[2] / QA[1]) ** 2, dC(1, 0)))
released = C(0, qA[0]) - C(0, qP[0])
print("  exergy released %.4f, share to material 2 %.3f" % (released, C(1, qP[1]) / released))

# Upper bound from output and elasticities at the accounting plan (nested concave maximisation)
p = [(YA / x) ** 2 for x in QA]
def bound(q):
    Q = capacities(q, e); return min(*Q, sum(a * b for a, b in zip(p, Q)))
best = golden_max(lambda a: golden_max(lambda b: bound((a, b)), 0, 0.75, 80)[1], 0, 0.4, 80)[1]
print("  largest gain consistent with local data %.2f%%" % (100 * (best / YA - 1)))

print("Sensitivity rows")
for rho in (0.5, 1, 2, 4, 8, 16):
    gains = []
    for e in (1.5, 2, 3, 5):
        qA, A = accounting(e); y = ces(capacities(production(e, rho), e), rho)
        gains.append(100 * (y / ces(capacities(qA, e), rho) - 1))
        if e == 3: share = 100 * y / A
    print("%g & %.2f & " % (rho, 1 / (1 + rho)) + " & ".join("%.2f" % g for g in gains) + r" & %.1f\\" % share)


# Gain at e = 3, rho = 1 when the unit cost of recovery is z / (1 - r / R)
def gain(z, R):
    a = [R * x for x in f]; b = 1 - R; qbar = [x * R / b for x in f]
    C = lambda j, q: z * R * q * (f[j] + q) / (a[j] - b * q)
    dC = lambda j, q: z * R * ((f[j] + 2 * q) * (a[j] - b * q) + b * q * (f[j] + q)) / (a[j] - b * q) ** 2
    def best(s, j):
        g = lambda q: dC(j, q) - 2 * (s / (m[j] + 2 * q)) ** 2
        return 0.0 if g(0) >= 0 else bisect(g, 0, qbar[j] * (1 - 1e-12))
    top = min(m[j] + 2 * qbar[j] for j in (0, 1)) * (1 - 1e-12)
    A = bisect(lambda x: x + sum(C(j, max(x - m[j], 0) / 2) for j in (0, 1)) - 3, 0, min(3, top))
    s = bisect(lambda s: s + sum(C(j, best(s, j)) for j in (0, 1)) - 3, 1e-9, 3)
    return 100 * (ces([m[j] + 2 * best(s, j) for j in (0, 1)] + [s], 1) / ces([max(x, A) for x in m] + [A], 1) - 1)

print("Gain by cost of the first unit (rows) and share limit 0.3, 0.5, 0.7, 0.8 (columns)")
for z in (0.25, 0.5, 1, 2, 3):
    print("  %.2f  " % z + "  ".join("%.1f" % gain(z, R) for R in (0.3, 0.5, 0.7, 0.8)))
