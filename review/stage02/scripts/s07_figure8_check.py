#!/usr/bin/env python3
"""
Stage 2, script 7: Figure 8 (figures/fig08_theta_sweep.pdf) against the exact relation of Section 2.

The marker centres are read from the vector content of the PDF and converted to data coordinates
with the grid lines of each panel.  They are compared with the plane-wave spectrum of the
homogeneous Case-H cell (lambda = mu = rho = 1, L = 1, l_iso = ell_i = 0.2, AR = 5), i.e. with
Eqs. (eq:L_components), (eq:double_stress), (eq:kinetic_energy_T) and (eq:strong_form):

    omega_T^2 = c_T^2 |k|^2 F / (1 + ell_i^2 |k|^2),   omega_L^2 = c_L^2 |k|^2 F / (1 + ell_i^2 |k|^2),
    F = 1 + (k^ . L(theta) . k^) |k|^2 / 10,          k = k_X + G or k_M + G.

Eigenvalues are counted with multiplicity, as in the finite-element eigenproblem of Section 4.

Run:  PYTHONPATH=/tmp/pylibs:/tmp/pdftools python3 review/stage02/scripts/s07_figure8_check.py
Requires: numpy, PyMuPDF (fitz).
"""
import sys

try:
    import numpy as np
    import fitz
except ImportError as exc:  # pragma: no cover
    sys.exit("numpy and PyMuPDF are required: %s" % exc)

FAIL = []
FINDINGS = []


def check(name, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    if not ok:
        FAIL.append(name)
    print(f"  [{status}] {name}" + (f"   {detail}" if detail else ""))


def finding(text):
    FINDINGS.append(text)
    print(f"  [FINDING] {text}")


print("=" * 78)
print("S07  Figure 8 against the exact relation of Section 2")
print("=" * 78)
print(f"  python {sys.version.split()[0]}, numpy {np.__version__}, PyMuPDF {fitz.__doc__.strip().splitlines()[0] if fitz.__doc__ else ''}")
print()

# ---------------------------------------------------------------------------
print("1. Exact spectrum at X and M for AR = 5")
l_iso, ell_i, AR = 0.2, 0.2, 5.0
l1sq, l2sq = l_iso**2 * AR, l_iso**2 / AR


def Lcomp(theta_deg):
    th = np.deg2rad(theta_deg)
    c, s = np.cos(th), np.sin(th)
    return l1sq * c * c + l2sq * s * s, l1sq * s * s + l2sq * c * c, (l2sq - l1sq) * c * s


def leff2(kx, ky, theta_deg):
    L11, L22, L12 = Lcomp(theta_deg)
    k2 = kx * kx + ky * ky
    return (L11 * kx * kx + 2 * L12 * kx * ky + L22 * ky * ky) / k2


def spectrum(kx0, ky0, theta_deg, nmax=4):
    """all plane-wave frequencies at k0 + G, both polarisations, sorted (multiplicity counted)."""
    out = []
    for m in range(-nmax, nmax + 1):
        for n in range(-nmax, nmax + 1):
            kx, ky = kx0 + 2 * np.pi * m, ky0 + 2 * np.pi * n
            k2 = kx * kx + ky * ky
            F = 1 + leff2(kx, ky, theta_deg) * k2 / 10
            wT = np.sqrt(k2 * F / (1 + ell_i**2 * k2))
            out.append((wT, "T", m, n))
            out.append((np.sqrt(3) * wT, "L", m, n))
    out.sort(key=lambda r: r[0])
    return out


thetas = [0, 15, 30, 45, 60, 75, 90]
X_exact = {}
M_exact = {}
for th in thetas:
    X_exact[th] = spectrum(np.pi, 0.0, th)
    M_exact[th] = spectrum(np.pi, np.pi, th)
print("    theta   X: branch 1 (T)   branch 3        L(X) = sqrt(3) T(X)    M: branch 1     branch 3")
for th in thetas:
    bx = X_exact[th]
    print(f"    {th:3d}     {bx[0][0]:.5f}         {bx[2][0]:.5f}          {bx[0][0] * np.sqrt(3):.5f}"
          f"              {M_exact[th][0][0]:.5f}       {M_exact[th][2][0]:.5f}")
print()

# ---------------------------------------------------------------------------
print("2. Marker centres read from the PDF")
doc = fitz.open("figures/fig08_theta_sweep.pdf")
page = doc[0]
drawings = page.get_drawings()
frames = [d["rect"] for d in drawings if d["type"] == "f" and d.get("fill") == (1.0, 1.0, 1.0)
          and 100 < d["rect"].width < 300]
frames = sorted(frames, key=lambda r: r.x0)[:2]
frame_a, frame_b = frames
gray = (0.6901198029518127, 0.6902418732643127, 0.6901045441627502)
grid = [d for d in drawings if d["type"] == "s" and d.get("color") == gray]
# the legend boxes are the two white rounded rectangles with a grey border; in the content stream the
# legend handles are drawn after their box, the data markers before it
legend_idx = [i for i, d in enumerate(drawings) if d["type"] == "fs" and d.get("fill") == (1.0, 1.0, 1.0)]


def ticks(frame):
    xs = sorted({round(d["rect"].x0, 2) for d in grid if d["rect"].width < 1e-6
                 and frame.x0 <= d["rect"].x0 <= frame.x1 and d["rect"].y0 >= frame.y0 - 1 and d["rect"].y1 <= frame.y1 + 1})
    ys = sorted({round(d["rect"].y0, 2) for d in grid if d["rect"].height < 1e-6
                 and frame.y0 <= d["rect"].y0 <= frame.y1 and d["rect"].x0 >= frame.x0 - 1 and d["rect"].x1 <= frame.x1 + 1})
    return np.array(xs), np.array(ys)


xa, ya = ticks(frame_a)
xb, yb = ticks(frame_b)
check("panel (a) has 7 vertical and 9 horizontal grid lines; panel (b) has 7 and 6",
      len(xa) == 7 and len(ya) == 9 and len(xb) == 7 and len(yb) == 6,
      f"panel (a) x {xa.tolist()} y {ya.tolist()}; panel (b) x {xb.tolist()} y {yb.tolist()}")
check("the grid lines are equally spaced in both panels",
      np.allclose(np.diff(xa), np.diff(xa)[0], atol=0.02) and np.allclose(np.diff(ya), np.diff(ya)[0], atol=0.02)
      and np.allclose(np.diff(xb), np.diff(xb)[0], atol=0.02) and np.allclose(np.diff(yb), np.diff(yb)[0], atol=0.02))
x_vals = np.arange(0, 91, 15, dtype=float)
ya_vals = 2.75 + 0.25 * np.arange(9)
yb_vals = 3.4 + 0.1 * np.arange(6)


def to_data(frame, xpix, ypix, xpix_ticks, ypix_ticks, xv, yv):
    """affine map from PDF coordinates to data coordinates (y axis inverted)."""
    px = np.polyfit(xpix_ticks, xv, 1)
    py = np.polyfit(ypix_ticks, yv, 1)
    return np.polyval(px, xpix), np.polyval(py, ypix)


markers = {"blue": [], "red": [], "green": [], "magenta": []}
hidden_by_legend = []
for i_d, d in enumerate(drawings):
    fill = d.get("fill")
    if fill is None:
        continue
    kinds = "".join(it[0] for it in d["items"])
    r = d["rect"]
    key = None
    if fill == (0.0, 0.0, 1.0) and kinds == "cccccccc":
        key = "blue"
    elif fill == (1.0, 0.0, 0.0) and kinds == "re":
        key = "red"
    elif fill == (0.0, 0.5, 0.0) and kinds == "lll":
        key = "green"
    elif fill == (0.75, 0.0, 0.75) and kinds == "llll":
        key = "magenta"
    if key is None:
        continue
    cx, cy = 0.5 * (r.x0 + r.x1), 0.5 * (r.y0 + r.y1)

    def inside(j):
        rr = drawings[j]["rect"]
        return rr.x0 <= cx <= rr.x1 and rr.y0 <= cy <= rr.y1

    preceding = [j for j in legend_idx if j < i_d]
    if preceding and inside(preceding[-1]):
        continue                                    # legend handle: inside the legend box drawn just before it
    markers[key].append((cx, cy))
    following = [j for j in legend_idx if j > i_d]
    if following and inside(following[0]):
        hidden_by_legend.append((key, round(cx, 2), round(cy, 2)))
for key in markers:
    markers[key] = sorted(markers[key])
check("seven data markers per series (the legend handles are excluded)",
      all(len(v) == 7 for v in markers.values()), {k: len(v) for k, v in markers.items()})


def series(key, frame, xpix_ticks, ypix_ticks, xv, yv):
    """ypix_ticks is sorted by increasing PDF coordinate (top to bottom), so it pairs with the reversed data values."""
    xs = np.array([m[0] for m in markers[key]])
    ys = np.array([m[1] for m in markers[key]])
    th = np.polyval(np.polyfit(xpix_ticks, xv, 1), xs)
    om = np.polyval(np.polyfit(ypix_ticks, np.asarray(yv)[::-1], 1), ys)
    return th, om


th_a, blue = series("blue", frame_a, xa, ya, x_vals, ya_vals)
_, red = series("red", frame_a, xa, ya, x_vals, ya_vals)
th_b, green = series("green", frame_b, xb, yb, x_vals, yb_vals)
_, magenta = series("magenta", frame_b, xb, yb, x_vals, yb_vals)
check("markers sit on theta = 0, 15, ..., 90 deg", np.allclose(th_a, x_vals, atol=0.01) and np.allclose(th_b, x_vals, atol=0.01))
if hidden_by_legend:
    finding("data markers lie underneath the legend box of panel (b): " + "; ".join(
        f"{k} marker at PDF ({x}, {y})" for k, x, y in hidden_by_legend)
        + " -- the theta = 0 deg point of both M-point series is covered by the legend")
print("    theta   blue (T(X))   red (legend: L(X))   green (branch 1 at M)   magenta (branch 3 at M)")
for i, th in enumerate(thetas):
    print(f"    {th:3d}     {blue[i]:.5f}       {red[i]:.5f}              {green[i]:.5f}                  {magenta[i]:.5f}")
print()

# ---------------------------------------------------------------------------
print("3. Comparison with the exact spectrum")
tol = 1e-4          # the plotted data agree with the exact relation to within 4e-5
b1x = np.array([X_exact[th][0][0] for th in thetas])
b3x = np.array([X_exact[th][2][0] for th in thetas])
b1m = np.array([M_exact[th][0][0] for th in thetas])
b3m = np.array([M_exact[th][2][0] for th in thetas])
Lx = np.array([X_exact[th][0][0] * np.sqrt(3) for th in thetas])
d_blue = np.max(np.abs(blue - b1x))
d_red3 = np.max(np.abs(red - b3x))
d_green = np.max(np.abs(green - b1m))
d_mag = np.max(np.abs(magenta - b3m))
check("panel (a), blue series = branch 1 at X (transverse mode at k = (pi/L, 0)), which is degenerate with branch 2",
      d_blue <= tol, f"max |figure - exact| = {d_blue:.2e}")
check("panel (a), red series = branch 3 at X (third eigenvalue, multiplicity counted)", d_red3 <= tol,
      f"max |figure - exact| = {d_red3:.2e}")
check("panel (b), green series = branch 1 at M (transverse mode at k = (pi/L, pi/L))", d_green <= tol,
      f"max |figure - exact| = {d_green:.2e}")
check("panel (b), magenta series = branch 3 at M (transverse mode at k = (pi/L, -pi/L), degenerate with branch 4)",
      d_mag <= tol, f"max |figure - exact| = {d_mag:.2e}")
check("panel (b) is symmetric about theta = 45 deg", np.max(np.abs(green - green[::-1])) < 1e-6
      and np.max(np.abs(magenta - magenta[::-1])) < 1e-6,
      f"max asymmetry {max(np.max(np.abs(green - green[::-1])), np.max(np.abs(magenta - magenta[::-1]))):.1e}")
check("panel (a), blue series decreases monotonically with theta", np.all(np.diff(blue) < 0))
print()

# ---------------------------------------------------------------------------
print("4. Downstream consistency (Section 6 text and Figure 8 legend)")
d_redL = np.abs(red - Lx)
if np.max(d_redL) > tol:
    finding("the red series of panel (a) is not the longitudinal branch at X: it equals branch 3 "
            f"(max deviation from L(X) = {np.max(d_redL):.3f}); at theta = 0 deg the figure shows {red[0]:.3f} "
            f"while L(X) = {Lx[0]:.4f}, and the y-axis of panel (a) ends at 4.79")
    print("       theta   red series   branch 3 at X   L(X) = sqrt(3) T(X)")
    for i, th in enumerate(thetas):
        print(f"       {th:3d}     {red[i]:.5f}      {b3x[i]:.5f}        {Lx[i]:.5f}")
text_T = (2.915, 2.672)
text_L = (5.050, 4.628)
dev_T = (text_T[0] - b1x[0], text_T[1] - b1x[-1])
dev_L = (text_L[0] - Lx[0], text_L[1] - Lx[-1])
rel = (abs(dev_T[0]) / b1x[0], abs(dev_T[1]) / b1x[-1], abs(dev_L[0]) / Lx[0], abs(dev_L[1]) / Lx[-1])
if max(rel) > 1e-3:
    finding("Section 6 quotes T(X) = 2.915 -> 2.672 and L(X) = 5.050 -> 4.628 at AR = 5, theta = 0 -> 90 deg; "
            f"the exact relation gives {b1x[0]:.4f} -> {b1x[-1]:.4f} and {Lx[0]:.4f} -> {Lx[-1]:.4f} "
            f"(relative deviations {rel[0]*100:.2f} %, {rel[1]*100:.2f} %, {rel[2]*100:.2f} %, {rel[3]*100:.2f} %; "
            f"the figure's own T(X) markers read {blue[0]:.3f} -> {blue[-1]:.3f})")
else:
    check("Section 6 text values agree with the exact relation", True)
print()

print("=" * 78)
if FAIL:
    print("S07 verdict: %d CHECK(S) FAILED: %s" % (len(FAIL), FAIL))
else:
    print("S07 verdict: FIGURE DATA REPRODUCED BY THE SECTION 2 RELATION; %d DOWNSTREAM FINDING(S)" % len(FINDINGS))
    for f_ in FINDINGS:
        print("  - " + f_)
print("=" * 78)
sys.exit(1 if FAIL else 0)
