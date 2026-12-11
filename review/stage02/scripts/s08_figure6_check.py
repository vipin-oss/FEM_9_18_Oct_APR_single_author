#!/usr/bin/env python3
"""
Stage 2, script 8: Figure 6 (figures/fig06_caseH_dispersion.pdf) against the exact relation of Section 2.

The vector content of the PDF is read directly: axis grid lines, the eight curves of each panel
(four dashed black = isotropic reference, four solid coloured = AR = 10 at theta = 0 deg / 45 deg)
and the legend.  Every plotted point is compared with the plane-wave spectrum of the homogeneous
Case-H cell that follows from Eqs. (eq:L_components), (eq:double_stress), (eq:kinetic_energy_T)
and (eq:strong_form):

    omega_T,L^2 = c_T,L^2 |k|^2 F / (1 + ell_i^2 |k|^2),   F = 1 + (k^ . L(theta) . k^) |k|^2 / 10,
    k = k_path + G,   G = (2 pi m / L, 2 pi n / L),   c_T = 1,  c_L = sqrt(3)   (Case H, L = 1).

The script reports which mode each curve follows on each leg, whether the plotted set is the
frequency-ordered spectrum of Sections 3-4, and whether the gap measures quoted in Section 6 and
Table 5 follow from the plotted branches.

Run:  PYTHONPATH=/tmp/pylibs:/tmp/pdftools python3 review/stage02/scripts/s08_figure6_check.py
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
print("S08  Figure 6 against the exact relation of Section 2")
print("=" * 78)
print(f"  python {sys.version.split()[0]}, numpy {np.__version__}, PyMuPDF {fitz.__doc__.strip().splitlines()[0] if fitz.__doc__ else ''}")
print()

# ---------------------------------------------------------------------------
print("1. Exact plane-wave spectrum along Gamma-X-M-Gamma")
l_iso, ell_i = 0.2, 0.2


def length_tensor(AR, theta_deg):
    l1sq, l2sq = l_iso**2 * AR, l_iso**2 / AR
    th = np.deg2rad(theta_deg)
    c, s = np.cos(th), np.sin(th)
    return l1sq * c * c + l2sq * s * s, l1sq * s * s + l2sq * c * c, (l2sq - l1sq) * c * s


def plane_waves(kx, ky, L11, L22, L12, nmax=3):
    """all frequencies at k + G with their mode labels; T modes are counted twice (two polarisations)."""
    out = []
    for m in range(-nmax, nmax + 1):
        for n in range(-nmax, nmax + 1):
            px, py = kx + 2 * np.pi * m, ky + 2 * np.pi * n
            k2 = px * px + py * py
            F = 1 + (L11 * px * px + 2 * L12 * px * py + L22 * py * py) / 10
            wT = np.sqrt(k2 * F / (1 + ell_i**2 * k2))
            out.append((wT, f"T({m},{n})"))
            out.append((wT, f"T({m},{n})"))
            out.append((np.sqrt(3) * wT, f"L({m},{n})"))
    out.sort(key=lambda r: r[0])
    return out


def path_point(j, N=40):
    """k along Gamma-X-M-Gamma; 3N + 1 samples, N per leg (the sampling of Table 8)."""
    leg = min(j // N, 2)
    s = (j - leg * N) / N
    if leg == 0:
        return s * np.pi, 0.0
    if leg == 1:
        return np.pi, s * np.pi
    return (1.0 - s) * np.pi, (1.0 - s) * np.pi


CASES = {"isotropic": length_tensor(1.0, 0.0), "AR10_th0": length_tensor(10.0, 0.0), "AR10_th45": length_tensor(10.0, 45.0)}
N = 40
ks = [path_point(j, N) for j in range(3 * N + 1)]
spec = {name: [plane_waves(kx, ky, *L) for kx, ky in ks] for name, L in CASES.items()}
print("    case          bands 1-4 at X                    bands 1-4 at M                    L(0,0) at X   L(0,0) at M")
for name in CASES:
    atX, atM = spec[name][N], spec[name][2 * N]
    Lx = [w for w, lab in atX if lab == "L(0,0)"][0]
    Lm = [w for w, lab in atM if lab == "L(0,0)"][0]
    print(f"    {name:12s}  {np.array2string(np.array([w for w, _ in atX[:4]]), precision=4)}  "
          f"{np.array2string(np.array([w for w, _ in atM[:4]]), precision=4)}  {Lx:.4f}        {Lm:.4f}")
print()

# ---------------------------------------------------------------------------
print("2. Geometry and curves read from the PDF")
doc = fitz.open("figures/fig06_caseH_dispersion.pdf")
page = doc[0]
drawings = page.get_drawings()
gray = (0.6901198029518127, 0.6902418732643127, 0.6901045441627502)
frames = sorted([d["rect"] for d in drawings if d["type"] == "f" and d.get("fill") == (1.0, 1.0, 1.0)
                 and 100 < d["rect"].width < 300], key=lambda r: r.x0)[:2]
grid = [d for d in drawings if d["type"] == "s" and d.get("color") == gray]


def ticks(frame):
    xs = sorted({round(d["rect"].x0, 2) for d in grid if d["rect"].width < 1e-6
                 and frame.x0 - 1 <= d["rect"].x0 <= frame.x1 + 1 and d["rect"].y0 >= frame.y0 - 1 and d["rect"].y1 <= frame.y1 + 1})
    ys = sorted({round(d["rect"].y0, 2) for d in grid if d["rect"].height < 1e-6
                 and frame.y0 - 1 <= d["rect"].y0 <= frame.y1 + 1 and d["rect"].x0 >= frame.x0 - 1 and d["rect"].x1 <= frame.x1 + 1})
    return np.array(xs), np.array(ys)


geom = [ticks(frame) for frame in frames]
check("each panel has 4 vertical grid lines (Gamma, X, M, Gamma) and 6 horizontal ones (0, ..., 5)",
      all(len(g[0]) == 4 and len(g[1]) == 6 for g in geom),
      "; ".join(f"x {g[0].tolist()} y {g[1].tolist()}" for g in geom))
XPATH = np.array([0.0, 1.0, 2.0, 3.0])
YVAL = np.arange(6, dtype=float)


def to_data(g, pts):
    """piecewise-linear map of the path coordinate (the three legs have different widths) and linear map of omega."""
    xs, ys = g
    return np.array([(np.interp(p[0], xs, XPATH), np.interp(p[1], ys, YVAL[::-1])) for p in pts])


curves = {0: [], 1: []}
for d in drawings:
    if d["type"] != "s" or len(d["items"]) < 50:
        continue
    pts = []
    for it in d["items"]:
        if it[0] == "l":
            for p in (it[1], it[2]):
                if not pts or abs(p.x - pts[-1][0]) > 1e-6 or abs(p.y - pts[-1][1]) > 1e-6:
                    pts.append((p.x, p.y))
    pts = np.array(pts)
    panel = 0 if pts[:, 0].mean() < 270 else 1
    col = d.get("color")
    style = {(0.0, 0.0, 0.0): "black dashed", (0.0, 0.0, 1.0): "blue solid", (1.0, 0.0, 0.0): "red solid"}.get(col, "other")
    curves[panel].append((style, to_data(geom[panel], pts)))
for panel in curves:
    curves[panel].sort(key=lambda c: (c[0], tuple(np.round(c[1][0], 6))))
styles = {0: sorted(c[0] for c in curves[0]), 1: sorted(c[0] for c in curves[1])}
check("panel (a): four dashed black and four solid blue curves; panel (b): four dashed black and four solid red curves",
      styles[0] == ["black dashed"] * 4 + ["blue solid"] * 4 and styles[1] == ["black dashed"] * 4 + ["red solid"] * 4,
      f"panel (a) {styles[0]}; panel (b) {styles[1]}")
check("every curve has 3N + 1 = 121 points (40 intervals per leg, Table 8)", all(len(c[1]) == 3 * N + 1 for p in curves for c in curves[p]))
dev_path = max(np.max(np.abs(c[1][:, 0] - np.arange(3 * N + 1) / N)) for p in curves for c in curves[p])
check("the path coordinate of every point is j/40, j = 0..120", dev_path < 2e-4, f"largest deviation {dev_path:.1e}")
print()

# ---------------------------------------------------------------------------
print("3. Which mode does each curve follow?")
panel_case = {0: ["isotropic", "AR10_th0"], 1: ["isotropic", "AR10_th45"]}
tol = 2e-3          # resolution of the plotted frequencies: 5 units over 175.5 pt, about 0.0015 per 0.05 pt


def nearest(case, j, w):
    """closest mode; among degenerate modes prefer the smallest |m| + |n|, then T before L."""
    cand = spec[case][j]
    best = min(abs(r[0] - w) for r in cand)
    ties = [r for r in cand if abs(r[0] - w) <= best + 1e-9]
    ties.sort(key=lambda r: (0 if r[1][0] == "T" else 1, abs(int(r[1][2:-1].split(",")[0])) + abs(int(r[1][2:-1].split(",")[1])), r[1]))
    return ties[0][1], best


def runs(seq):
    out, start = [], 0
    for i in range(1, len(seq) + 1):
        if i == len(seq) or seq[i] != seq[start]:
            out.append(f"{seq[start]} [{start}-{i - 1}]" if i - start > 1 else f"{seq[start]} [{start}]")
            start = i
    return " -> ".join(out)


max_dev = 0.0
ident = {}
for panel in (0, 1):
    for style, data in curves[panel]:
        case = panel_case[panel][0 if style == "black dashed" else 1]
        labs, devs = [], []
        for j in range(3 * N + 1):
            lab, dv = nearest(case, j, data[j, 1])
            labs.append(lab)
            devs.append(dv)
        max_dev = max(max_dev, max(devs))
        ident[(panel, style, tuple(np.round(data[[0, N, 2 * N, 3 * N], 1], 3)))] = (case, labs, devs)
        print(f"    panel ({'ab'[panel]}) {style:12s} {case:10s} max dev {max(devs):.1e} | "
              f"G-X: {runs(labs[0:N + 1])} | X-M: {runs(labs[N:2 * N + 1])} | M-G: {runs(labs[2 * N:3 * N + 1])}")
check("every plotted point lies on a plane-wave branch of the exact Section 2 relation for the case named in the legend",
      max_dev < tol, f"largest deviation {max_dev:.1e}")
print()

# ---------------------------------------------------------------------------
print("4. Are the plotted curves the frequency-ordered bands 1-4 of Sections 3-4?")
for panel in (0, 1):
    for case in panel_case[panel]:
        here = [c for c in curves[panel] if (c[0] == "black dashed") == (case == "isotropic")]
        valsX = sorted(round(float(c[1][N, 1]), 3) for c in here)
        valsM = sorted(round(float(c[1][2 * N, 1]), 3) for c in here)
        valsG = sorted(round(float(c[1][0, 1]), 3) for c in here)
        bX = [round(float(w), 3) for w, _ in spec[case][N][:4]]
        bM = [round(float(w), 3) for w, _ in spec[case][2 * N][:4]]
        Lx = [w for w, lab in spec[case][N] if lab == "L(0,0)"][0]
        print(f"    panel ({'ab'[panel]}) {case:10s}: plotted at Gamma {valsG}, at X {valsX}, at M {valsM}; "
              f"frequency-ordered bands 1-4 at X {bX}, at M {bM}; L(0,0) at X {Lx:.3f}")
        if not (valsX == bX and valsM == bM):
            finding(f"panel ({'ab'[panel]}), {case}: the four curves are tracked modes, not the frequency-ordered bands 1-4 "
                    f"of the full spectrum: at X they take the values {valsX} while bands 1-4 are {bX} and the longitudinal "
                    f"branch L(0,0) is at {Lx:.3f}; at Gamma they take {valsG}")
print()

# ---------------------------------------------------------------------------
print("5. Acoustic origin and zone-edge values")
for panel in (0, 1):
    for case in panel_case[panel]:
        here = [c for c in curves[panel] if (c[0] == "black dashed") == (case == "isotropic")]
        n0 = sum(abs(c[1][0, 1]) < 1e-3 for c in here)
        check(f"panel ({'ab'[panel]}), {case}: two of the four curves start at zero frequency at Gamma "
              "('the two acoustic branches have a common origin at Gamma')", n0 == 2, f"{n0} curves start at 0")
for case in CASES:
    panel = 0 if case != "AR10_th45" else 1
    here = [c for c in curves[panel] if (c[0] == "black dashed") == (case == "isotropic")]
    wX, wM = spec[case][N][0][0], spec[case][2 * N][0][0]
    gotX, gotM = min(c[1][N, 1] for c in here), min(c[1][2 * N, 1] for c in here)
    check(f"{case}: the lowest curve passes through the exact transverse values at X and M",
          abs(gotX - wX) < tol and abs(gotM - wM) < tol, f"figure {gotX:.4f} / {gotM:.4f}, exact {wX:.4f} / {wM:.4f}")
print()

# ---------------------------------------------------------------------------
print("6. Gap measures of Section 6 and Table 5 from the plotted branches")
print("    definition tested: at every sample the four plotted values are sorted; band 2 and band 3 are the second")
print("    and third of them; Delta = min(band 3) - max(band 2) over the leg (GX, XM, MG) or the whole path")
quoted = {"isotropic": (0.041, -0.32), "AR10_th0": (-0.002, -0.24), "AR10_th45": (0.004, -0.29)}
fig_delta = {}
for panel, case in ((0, "isotropic"), (0, "AR10_th0"), (1, "AR10_th45")):
    here = [c for c in curves[panel] if (c[0] == "black dashed") == (case == "isotropic")]
    V = np.sort(np.array([c[1][:, 1] for c in here]), axis=0)
    legs = {"GX": slice(0, N + 1), "XM": slice(N, 2 * N + 1), "MG": slice(2 * N, 3 * N + 1), "path": slice(0, 3 * N + 1)}
    res = {k: V[2, s].min() - V[1, s].max() for k, s in legs.items()}
    j3 = int(V[2, :N + 1].argmin())
    j2 = int(V[1, :N + 1].argmax())
    fig_delta[case] = res["GX"]
    print(f"    {case:10s} figure data: " + ", ".join(f"Delta_{k} = {v:+.4f}" for k, v in res.items())
          + f"   (GX: band 3 minimum at sample {j3}, band 2 maximum at sample {j2})")
    q = quoted[case]
    check(f"{case}: the quoted Delta_GX = {q[0]:+.3f} and Delta_path = {q[1]:+.2f} (Table 5) follow from the plotted branches",
          abs(res["GX"] - q[0]) < 1.5e-3 and abs(res["path"] - q[1]) < 5e-3,
          f"figure data {res['GX']:+.4f} / {res['path']:+.4f}")
    if case != "isotropic":
        v2 = sorted((c[1][j2, 1], nearest(case, j2, c[1][j2, 1])[0]) for c in here)
        v3 = sorted((c[1][j3, 1], nearest(case, j3, c[1][j3, 1])[0]) for c in here)
        print(f"      at sample {j2}: " + ", ".join(f"{a:.4f} = {b}" for a, b in v2)
              + f";  at sample {j3}: " + ", ".join(f"{a:.4f} = {b}" for a, b in v3))


def tracked_gx(case, s_):
    """the four tracked values on Gamma-X read off the mode labels of section 3 (branches that cross merge)."""
    pw = {lb: w for w, lb in plane_waves(s_ * np.pi, 0.0, *CASES[case])}
    if case == "isotropic":
        vals = [pw["T(0,0)"], pw["T(-1,0)"], pw["T(0,1)"], min(pw["L(0,0)"], pw["T(0,1)"])]
    elif case == "AR10_th0":
        vals = [pw["T(0,0)"], pw["T(0,-1)"], pw["T(-1,0)"] if s_ >= 0.65 else pw["T(0,-1)"], min(pw["L(0,0)"], pw["T(0,-1)"])]
    else:
        vals = [pw["T(0,0)"], pw["T(0,1)"] if s_ >= 0.9 else pw["T(-1,-1)"], pw["T(-1,0)"] if s_ >= 0.3 else pw["T(1,1)"],
                min(pw["L(0,0)"], pw["T(-1,-1)"])]
    return sorted(vals)


def delta_gx(case, NN):
    V = np.array([tracked_gx(case, j / NN) for j in range(NN + 1)])
    return V[:, 2].min() - V[:, 1].max()


print("    the same quantity from the exact relation with the tracked set, N intervals on Gamma-X:")
for case in ("isotropic", "AR10_th0", "AR10_th45"):
    fine = [(NN, delta_gx(case, NN)) for NN in (40, 80, 160, 320, 5120)]
    print(f"      {case:10s} " + ", ".join(f"N={n}: {d:+.4f}" for n, d in fine))
    check(f"{case}: the exact relation reproduces the figure value of Delta_GX on the 41-sample leg",
          abs(fine[0][1] - fig_delta[case]) < 1.5e-3, f"N=40: {fine[0][1]:+.4f}, figure {fig_delta[case]:+.4f}")
    if abs(fine[-1][1]) < 1e-2 and abs(fine[0][1]) > 1e-3:
        finding(f"{case}: Delta_GX = {fig_delta[case]:+.4f} depends on the path sampling: the exact relation gives "
                f"{fine[1][1]:+.4f} with 81 samples and {fine[-1][1]:+.4f} with 5121 samples, because the longitudinal "
                f"branch L(0,0) crosses a folded transverse branch exactly on Gamma-X; the value is a residual of that "
                f"crossing, not a spectral separation")
    elif abs(fine[-1][1]) >= 1e-2:
        finding(f"{case}: Delta_GX = {fig_delta[case]:+.4f} depends on the path sampling: the exact relation gives "
                f"{fine[1][1]:+.4f} with 81 samples and {fine[-1][1]:+.4f} with 5121 samples; band 2 attains its maximum "
                f"on a single sample next to the crossing of L(0,0) and T(-1,0) at k = 0.732 pi/L")
# the largest value of the design map, (theta, AR) = (0 deg, 7), with the tracked set of the isotropic panel
L11, L22, L12 = length_tensor(7.0, 0.0)


def ar7_bands(NN):
    b2, b3 = [], []
    for j in range(NN + 1):
        s_ = j / NN
        pw = {lb: w for w, lb in plane_waves(s_ * np.pi, 0.0, L11, L22, L12)}
        vals = sorted((pw["T(0,0)"], pw["T(-1,0)"], pw["T(0,1)"], min(pw["L(0,0)"], pw["T(0,1)"])))
        b2.append(vals[1])
        b3.append(vals[2])
    return np.array(b2), np.array(b3)


b2, b3 = ar7_bands(N)
d7 = b3.min() - b2.max()
d7b = ar7_bands(2 * N)
d7b = d7b[1].min() - d7b[0].max()
check("(theta, AR) = (0 deg, 7): the largest design-map value Delta_GX = 0.0677 is reproduced with the tracked set "
      "{T(0,0), L(0,0), T(-1,0), T(0,1)}", abs(d7 - 0.0677) < 1.5e-3,
      f"exact relation, 41 samples: {d7:+.4f}; 81 samples: {d7b:+.4f}")
print()

# ---------------------------------------------------------------------------
print("7. Legend and rendering")
legend_boxes = [d["rect"] for d in drawings if d["type"] == "fs" and d.get("fill") == (1.0, 1.0, 1.0)]
handles = [d for d in drawings if d["type"] == "s" and len(d["items"]) == 2
           and any(d["rect"].x0 > lb.x0 and d["rect"].x1 < lb.x1 and d["rect"].y0 > lb.y0 and d["rect"].y1 < lb.y1 for lb in legend_boxes)]


def is_dashed(d):
    ds = (d.get("dashes") or "").strip()
    return ds.startswith("[") and not ds.startswith("[]")


texts = [s["text"] for b in page.get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"]]
check("the legend has two handles per panel: a dashed black line and a solid coloured line",
      len(handles) == 4 and sum(is_dashed(h) for h in handles) == 2,
      f"{len(handles)} handles, {sum(is_dashed(h) for h in handles)} dashed")
check("the legend texts are 'AR = 1 (Isotropic)' and 'AR = 10, theta = 0 deg / 45 deg'",
      texts.count("AR = 1 (Isotropic)") == 2 and texts.count("AR = 10,") == 2 and texts.count("= 0") == 2 and texts.count("= 45") == 2)
glyphs = [d for d in drawings if d["type"] == "f" and d.get("fill") == (0.0, 0.0, 0.0) and 3 < d["rect"].width < 8 and 5 < d["rect"].height < 10]
check("the theta and degree glyphs are vector outlines (not text spans): they render correctly but are not extractable",
      len(glyphs) >= 8, f"{len(glyphs)} glyph outlines of the size of theta and the degree sign")
overlap = []
for panel in (0, 1):
    xs, ys = geom[panel]
    for lb in legend_boxes:
        if not (frames[panel].x0 <= lb.x0 and lb.x1 <= frames[panel].x1):
            continue
        for style, data in curves[panel]:
            xpix = np.interp(data[:, 0], XPATH, xs)
            ypix = np.interp(data[:, 1], YVAL[::-1], ys)
            inside = (xpix > lb.x0) & (xpix < lb.x1) & (ypix > lb.y0) & (ypix < lb.y1)
            if inside.any():
                overlap.append((panel, style, int(inside.sum()), float(data[inside, 1].min()), float(data[inside, 1].max())))
if overlap:
    finding("the translucent legend box of each panel is drawn over the data: " + "; ".join(
        f"panel ({'ab'[p]}) {s}: {n} points between omega = {a:.2f} and {b:.2f}" for p, s, n, a, b in overlap))
coincident = []
for panel in (0, 1):
    for style in ("black dashed", "blue solid", "red solid"):
        here = [c[1][:, 1] for c in curves[panel] if c[0] == style]
        if len(here) < 2:
            continue
        for leg, sl in (("GX", slice(0, N + 1)), ("XM", slice(N, 2 * N + 1)), ("MG", slice(2 * N, 3 * N + 1))):
            n_pairs = sum(int((np.abs(here[a_][sl] - here[b_][sl]) < 1e-3).all()) for a_ in range(len(here)) for b_ in range(a_ + 1, len(here)))
            if n_pairs:
                coincident.append((panel, style, leg, n_pairs))
if coincident:
    finding("pairs of curves of the same case coincide on whole legs and are drawn on top of each other (two dashed "
            "curves then look like one solid line): " + "; ".join(
                f"panel ({'ab'[p]}) {s}, leg {leg}: {n} pair(s)" for p, s, leg, n in coincident))
print()

print("=" * 78)
if FAIL:
    print("S08 verdict: %d CHECK(S) FAILED: %s" % (len(FAIL), FAIL))
else:
    print("S08 verdict: FIGURE DATA REPRODUCED BY THE SECTION 2 RELATION; %d DOWNSTREAM FINDING(S)" % len(FINDINGS))
    for f_ in FINDINGS:
        print("  - " + f_)
print("=" * 78)
sys.exit(1 if FAIL else 0)
