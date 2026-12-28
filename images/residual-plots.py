# Draws images/residual-plots.svg: scaled residuals of two linear models fitted to simulated data,
# in the style of the DHARMa residual plot. Run: python images/residual-plots.py
import os
from math import erf, sqrt
import numpy as np

rng = np.random.default_rng(3)
n, W, H, S = 130, 330, 190, 12          # points, panel width and height, symbol space at the edges
grid = np.linspace(0, 1, 41)

def residuals(quadratic):
    x = np.sort(rng.uniform(-1, 1, n))
    y = x + quadratic * x**2 + rng.normal(0, 0.5, n)
    r = y - np.polyval(np.polyfit(x, y, 1), x)
    return np.array([0.5 * (1 + erf(v / r.std() / sqrt(2))) for v in r])

def smooth_quantile(rank, res, q):      # weighted local quantile, then a cubic polynomial
    fit = []
    for g in grid:
        w = np.exp(-0.5 * ((rank - g) / 0.12) ** 2)
        o = np.argsort(res)
        fit.append(res[o][np.searchsorted(np.cumsum(w[o]) / w.sum(), q)])
    return np.clip(np.polyval(np.polyfit(grid, fit, 3), grid), 0, 1)

def panel(x0, title, res, colour):
    rank = np.linspace(0, 1, n)
    X = lambda v: x0 + S + v * (W - 2 * S)
    Y = lambda v: 34 + S + (1 - v) * (H - 2 * S)
    out = [f'<text x="{x0 + W / 2}" y="20" text-anchor="middle" font-weight="600">{title}</text>',
           f'<rect x="{x0}" y="34" width="{W}" height="{H}" fill="none" stroke="#212529"/>']
    for q in (0.25, 0.5, 0.75):
        f = smooth_quantile(rank, res, q)
        half = 0.055 + 0.07 * (2 * grid - 1) ** 2
        band = [f'{X(g):.0f},{Y(min(v, 1.03)):.0f}' for g, v in zip(grid, f + half)] + \
               [f'{X(g):.0f},{Y(max(v, -0.03)):.0f}' for g, v in zip(grid[::-1], (f - half)[::-1])]
        line = [f'{X(g):.0f},{Y(v):.1f}' for g, v in zip(grid, f)]
        out += [f'<polygon points="{" ".join(band)}" fill="#000" fill-opacity=".12"/>',
                f'<path d="M{x0} {Y(q):.0f}h{W}" stroke="#212529" stroke-dasharray="3 3" stroke-width=".8"/>',
                f'<polyline points="{" ".join(line)}" fill="none" stroke="{colour}" stroke-width="2.2"/>']
        out.append(f'<text x="{x0 - 7}" y="{Y(q) + 4:.0f}" text-anchor="end" font-size="12">{q:.2f}</text>')
    out.append('<g fill="none" stroke="#212529">' + ''.join(
        f'<circle cx="{X(a):.0f}" cy="{Y(b):.0f}" r="3.2"/>' for a, b in zip(rank, res)) + '</g>')
    return '\n'.join(out)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 776 232" font-family="system-ui, 'Segoe UI', Roboto, Arial, sans-serif" font-size="14" fill="#212529">
{panel(40, "Correct model", residuals(0), "#212529")}
{panel(440, "Missing quadratic effect", residuals(1.5), "#d0314d")}
</svg>
'''
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'residual-plots.svg'), 'w', newline='\n') as f:
    f.write(svg)
