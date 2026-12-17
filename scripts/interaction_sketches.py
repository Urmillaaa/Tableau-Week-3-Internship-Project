"""
Week 3: draw the five interaction sketches from the cleaned UDISE+ tables.

Usage: python scripts/interaction_sketches.py images data/clean
"""
import logging
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, FancyArrowPatch, Polygon
from matplotlib.colors import LinearSegmentedColormap
import pandas as pd
OUT, CLEAN = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)   # fall back quietly if a font is missing
plt.rcParams.update({"font.family": ["Carlito", "Calibri", "DejaVu Sans"], "font.size": 10})
INK, GREY, LINE, NAVY, PURPLE = "#1F2937", "#4B5563", "#9CA3AF", "#1F3864", "#54278F"
P1, P2, P3, BOYS, GIRLS, FLAG, HOT = "#D1C4E9", "#A88FD6", "#6A3FB5", "#1170AA", "#C85200", "#C4C8CE", "#B42318"
FILL = {"sheet": "#FFFFFF", "text": "#FFF8E1", "filter": "#E3F2FD", "legend": "#F3E5F5", "ban": "#EEF2F7"}
EDGE = {"sheet": "#6B7280", "text": "#C9A227", "filter": "#1E88E5", "legend": "#8E24AA", "ban": "#1F3864"}
CMAP = LinearSegmentedColormap.from_list("p", ["#EDE7F6", "#54278F"])
drop = pd.read_csv(CLEAN / "dropout_long.csv"); prof = pd.read_csv(CLEAN / "state_profile_2025_26.csv")
YRS = ["2022-23", "2023-24", "2024-25", "2025-26"]; LEVELS = ["Primary", "Upper Primary", "Secondary"]
V = "Sec_Dropout_2025_26"
st = prof[prof.State != "India"].copy(); small = set(st.loc[st.Flag_Small_Enrolment, "State"])
rk = st.sort_values([V, "State"], ascending=[False, True]).reset_index(drop=True)

def series(s, l):
    d = drop[(drop.State == s) & (drop.Level == l) & (drop.Gender == "Total")]
    return d.set_index("Year").loc[YRS, "Dropout_Rate"].tolist()
def val(s, l, g):
    return float(drop[(drop.State == s) & (drop.Level == l) & (drop.Gender == g) & (drop.Year == "2025-26")].Dropout_Rate.iloc[0])
def rough(p):
    p.set_sketch_params(1.1, 140, 3); p.set_joinstyle("round"); return p
def box(ax, x, y, w, h, kind="sheet", lw=1.4, z=1, r=6):
    ax.add_patch(rough(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=FILL[kind], ec=EDGE[kind], lw=lw, zorder=z)))
def zone(ax, x, y, w, h, kind, label, note=None, size=11.5):
    box(ax, x + 5, y + 5, w - 10, h - 10, kind)
    ax.text(x + 16, y + 24, label, fontsize=size, fontweight="bold", color=INK, va="center")
    if note: ax.text(x + 16, y + 42, note, fontsize=9.6, color=GREY, va="top", linespacing=1.3)
def pin(ax, x, y, t, fs=9.4, r=15):
    ax.add_patch(Circle((x, y), r, fc=HOT, ec="white", lw=1.2, zorder=20))
    ax.text(x, y + .5, t, color="white", fontsize=fs, fontweight="bold", ha="center", va="center", zorder=21)
def cursor(ax, x, y, s=1.0):
    pts = [(0, 0), (0, 25), (6, 20), (10.5, 29), (15, 27), (10.5, 18), (18, 18)]
    ax.add_patch(Polygon([(x + a * s, y + b * s) for a, b in pts], fc="white", ec="black", lw=1.5, zorder=25))
def arrow(ax, a, b, rad=0.0, c=HOT, lw=2):
    ax.add_patch(FancyArrowPatch(a, b, connectionstyle=f"arc3,rad={rad}", arrowstyle="-|>", mutation_scale=15, color=c, lw=lw, zorder=18))
def control(ax, y, lab, v, changed=False):
    ax.text(996, y, lab, fontsize=10.2, fontweight="bold", color=INK, va="center")
    ax.add_patch(rough(Rectangle((996, y + 13), 188, 30, fc="#FFF1F0" if changed else "white", ec=HOT if changed else "#1E88E5", lw=1.6 if changed else 1.1)))
    ax.text(1005, y + 28.5, v, fontsize=10, color=INK, va="center", fontweight="bold" if changed else "normal")
    ax.text(1176, y + 28.5, "▼", fontsize=7, color="#1E88E5", va="center", ha="right", family="DejaVu Sans")
def page(title):
    fig = plt.figure(figsize=(10.4, 7.2), dpi=200)
    ax = fig.add_axes([0.005, 0.045, 0.99, 0.905]); ax.set_xlim(-4, 1204); ax.set_ylim(804, -4); ax.axis("off")
    ax.add_patch(rough(Rectangle((0, 0), 1200, 800, fc="#FCFCFC", ec=INK, lw=1.8)))
    fig.text(0.008, 0.988, title, fontsize=15, fontweight="bold", color=NAVY, va="top")
    fig.text(0.008, 0.02, "Red circles (E1 to E10) match the element list in section 3. Red outlines show what has changed after the click.", fontsize=10.2, color=HOT, va="center")
    return fig, ax
def tipbox(ax, x, y, w, h, z=15):
    ax.add_patch(FancyBboxPatch((x + 4, y + 5), w, h, boxstyle="round,pad=0,rounding_size=5", fc="#00000022", ec="none", zorder=z))
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=5", fc="white", ec=INK, lw=1.2, zorder=z))

# ================================================= Sketch 1: Dashboard 1 in use
fig, ax = page("Interaction sketch 1: Dashboard 1 after the visitor clicks “Secondary” and picks Class 10")
box(ax, 5, 5, 1190, 72, "text"); ax.text(18, 30, "Where India’s students leave school: dropout jumps after Class 8", fontsize=13, fontweight="bold", color=INK, va="center")
ax.text(18, 57, "UDISE+ 2025-26, Existing Structure, All-India", fontsize=10, color=GREY, va="center")
ax.add_patch(rough(FancyBboxPatch((1010, 20), 172, 40, boxstyle="round,pad=0,rounding_size=14", fc="white", ec=PURPLE, lw=1.6)))
ax.text(1096, 40, "Read with care", fontsize=10.5, color=PURPLE, fontweight="bold", ha="center", va="center"); pin(ax, 1006, 22, "E9")
for i, (l, v) in enumerate([("Secondary dropout", "9.5%"), ("Reach Class 12", "51.9%"), ("Boys / girls", "10.9 / 8.0"), ("Since 2022-23", "−6.9 pts")]):
    zone(ax, i * 245, 82, 245, 100, "ban", l); ax.text(i * 245 + 122, 145, v, fontsize=20, fontweight="bold", color=NAVY, ha="center", va="center")
zone(ax, 0, 182, 330, 568, "sheet", "The Class 9 cliff", "Click a bar to follow that level")
for i, (l, c) in enumerate(zip(LEVELS, (P1, P2, P3))):
    v = series("India", l)[-1]; h = 290 * v / 9.5; x = 34 + i * 92; on = l == "Secondary"
    ax.add_patch(rough(Rectangle((x, 690 - h), 66, h, fc=c, ec=HOT if on else INK, lw=2.6 if on else .7, alpha=1 if on else .4)))
    ax.text(x + 33, 690 - h - 12, f"{v}%", ha="center", va="center", fontsize=11, fontweight="bold", color=INK)
    ax.text(x + 33, 698, l.replace(" ", "\n"), ha="center", va="top", fontsize=9.6, color=INK, linespacing=1)
cursor(ax, 262, 470)
tipbox(ax, 36, 250, 272, 112)
ax.text(48, 268, "Secondary (Classes 9-10)", fontsize=10.6, fontweight="bold", color=P3, va="center", zorder=16)
ax.text(48, 303, "9.5% left school during 2025-26,\nalmost 1 in every 10 students.", fontsize=9.8, color=INK, va="center", zorder=16, linespacing=1.2, transform=ax.transData)
ax.text(48, 343, "See this level by state →", fontsize=10.2, color="#1155CC", va="center", zorder=16, fontweight="bold")
pin(ax, 306, 448, "E1"); pin(ax, 304, 343, "E4"); pin(ax, 304, 254, "E8")
zone(ax, 330, 182, 325, 568, "sheet", "The leaky pipeline", "100 children who started Class 1")
for k in range(100):
    r, c = divmod(k, 10); ax.add_patch(Rectangle((365 + c * 26, 300 + r * 26), 21, 21, fc=P3 if k < 70 else "#E5E7EB", ec="none"))
ax.text(492, 592, "70 of 100 reach Class 10", fontsize=12, fontweight="bold", color=P3, ha="center")
ax.text(492, 620, "Class 5: 91    Class 8: 84    Class 12: 52", fontsize=10, color=GREY, ha="center")
zone(ax, 655, 182, 325, 568, "sheet", "Is it getting better?", "The clicked level stays bright")
xs = [700, 772, 844, 916]; Y = lambda v: 690 - 310 * v / 17
for l, c in zip(LEVELS, (P1, P2, P3)):
    s = series("India", l); on = l == "Secondary"
    ax.plot(xs, [Y(v) for v in s], color=c if on else "#D6D9DE", lw=3.4 if on else 2, marker="o", ms=7 if on else 4)
    if on:
        for x, v in zip(xs, s): ax.text(x + 4, Y(v) - 17, f"{v}", fontsize=10.5, fontweight="bold", color=P3, ha="center")
for x, y in zip(xs, YRS): ax.text(x, 712, y, fontsize=8.8, color=INK, ha="center")
zone(ax, 980, 82, 220, 668, "filter", "Control panel")
control(ax, 138, "Gender (filter)", "Total"); pin(ax, 1186, 138, "E3")
control(ax, 214, "Class reached", "Class 10", True); pin(ax, 1186, 214, "E2")
zone(ax, 986, 280, 208, 150, "legend", "Level colours")
for j, (l, c) in enumerate(zip(LEVELS, (P1, P2, P3))):
    ax.add_patch(Rectangle((1004, 324 + j * 31), 18, 18, fc=c)); ax.text(1032, 333 + j * 31, l, fontsize=10.4, va="center")
zone(ax, 986, 436, 208, 238, "text", "How to use", "1. Click a level bar to\n    follow it over time.\n2. Change the class to see\n    who is still in school.\n3. Hover for details.\n\nClick an empty spot to\nclear your selection.")
ax.add_patch(rough(FancyBboxPatch((1000, 688), 180, 42, boxstyle="round,pad=0,rounding_size=12", fc=NAVY, ec=NAVY)))
ax.text(1090, 709, "State explorer →", fontsize=11, color="white", fontweight="bold", ha="center", va="center")
box(ax, 5, 755, 1190, 40, "text"); ax.text(18, 776, "Source: UDISE+ 2025-26, Tables 6.13 to 6.15; Rajya Sabha Q1131 for earlier years.", fontsize=9.8, color=GREY, va="center")
fig.savefig(OUT / "sketch1_dashboard1_in_use.png", facecolor="white"); plt.close(fig)

# ================================================= Sketch 2: Dashboard 2 in use
fig, ax = page("Interaction sketch 2: Dashboard 2 after the visitor picks “South” and clicks Karnataka")
box(ax, 5, 5, 1190, 72, "text")
ax.text(18, 30, "Secondary dropout by State/UT, 2025-26", fontsize=13, fontweight="bold", color=INK, va="center")
ax.text(18, 57, "In Karnataka, about 18 of every 100 secondary students left school in 2025-26. That is 8.6 points above India.", fontsize=10.8, color=HOT, va="center", fontweight="bold")
ax.add_patch(rough(FancyBboxPatch((1010, 20), 172, 40, boxstyle="round,pad=0,rounding_size=14", fc="white", ec=PURPLE, lw=1.6)))
ax.text(1096, 40, "Read with care", fontsize=10.5, color=PURPLE, fontweight="bold", ha="center", va="center"); pin(ax, 1006, 22, "E9")
zone(ax, 0, 82, 420, 668, "sheet", "Map of India", "The map zooms to the chosen region.\nTiles stand in for the map shapes.")
for _, r in st.iterrows():
    x, y = 22 + r.Tile_Col * 43, 205 + r.Tile_Row * 43; on = r.Region == "South"
    ax.add_patch(Rectangle((x, y), 39, 39, fc=CMAP(r[V] / 20) if on else "white", ec=HOT if r.Code == "KA" else ("white" if on else "#D6D9DE"), lw=3 if r.Code == "KA" else 1, zorder=3 if r.Code == "KA" else 2))
    ax.text(x + 19.5, y + 20, r.Code, fontsize=9, ha="center", va="center", color=("white" if r[V] > 9.4 else INK) if on else "#B6BBC3", zorder=4)
cursor(ax, 88, 441, .8); pin(ax, 47, 482, "E6")
tipbox(ax, 215, 560, 190, 128)
ax.text(227, 578, "Andhra Pradesh", fontsize=10.6, fontweight="bold", color=P3, va="center", zorder=16)
ax.text(227, 606, "9.7%, 0.2 above India\nBoys 12.0   Girls 7.2", fontsize=9.6, color=INK, va="center", zorder=16, linespacing=1.25)
ap = series("Andhra Pradesh", "Secondary"); tx = [238, 285, 332, 379]; ty = [675 - (v - 8) * 4.2 for v in ap]
ax.plot(tx, ty, color=P3, lw=2, marker="o", ms=4, zorder=17)
pin(ax, 402, 562, "E8"); ax.plot([148, 215], [492, 565], color=INK, lw=.9, ls=":")
zone(ax, 420, 82, 270, 668, "sheet", "South: 6 States/UTs")
ax.add_patch(rough(FancyBboxPatch((436, 122), 130, 30, boxstyle="round,pad=0,rounding_size=10", fc="#FFF1F0", ec=HOT, lw=1.6)))
ax.text(501, 137, "← All regions", fontsize=10.4, color=HOT, fontweight="bold", ha="center", va="center"); pin(ax, 584, 137, "E5")
so = rk[rk.Region == "South"].reset_index(drop=True)
for i, r in so.iterrows():
    y = 190 + i * 88; w = 190 * r[V] / 18.1; on = r.Code == "KA"
    ax.text(438, y - 4, r.State, fontsize=10.2, color=INK, fontweight="bold" if on else "normal", va="bottom", zorder=6, bbox=dict(fc="white", ec="none", pad=.6))
    ax.add_patch(rough(Rectangle((438, y), w, 34, fc=P3 if on else P1, ec=HOT if on else "none", lw=2.2 if on else 0)))
    ax.text(438 + w + 7, y + 17, f"{r[V]}", fontsize=10.6, fontweight="bold", va="center")
xi = 438 + 190 * 9.5 / 18.1; ax.plot([xi, xi], [186, 718], color=INK, ls="--", lw=1.1); ax.text(xi, 728, "India 9.5", fontsize=9.4, ha="center", va="center")
zone(ax, 690, 82, 290, 310, "ban", "State profile card")
ka = st[st.Code == "KA"].iloc[0]
ax.text(706, 136, "Karnataka", fontsize=13, fontweight="bold", color=NAVY, va="center"); ax.text(706, 178, "18.1%", fontsize=25, fontweight="bold", color=P3, va="center")
ax.text(822, 169, "8.6 above India", fontsize=10.6, color=HOT, fontweight="bold", va="center"); ax.text(822, 191, "highest of 36", fontsize=10.6, va="center")
ax.text(706, 222, "Boys 22.0", fontsize=11, color=BOYS, fontweight="bold", va="center"); ax.text(792, 222, "Girls 13.9", fontsize=11, color=GIRLS, fontweight="bold", va="center")
ks = series("Karnataka", "Secondary"); mx = [728, 795, 862, 929]; yy = lambda v: 338 - (v - 14) * 8
ax.plot(mx, [yy(v) for v in ks], color=P3, lw=2.4, marker="o", ms=5)
for x, v, yr in zip(mx, ks, YRS):
    ax.text(x, yy(v) + (15 if yr == "2022-23" else -14), f"{v}", fontsize=9.2, ha="center", va="center"); ax.text(x, 373, yr, fontsize=8.4, ha="center", va="center", color=GREY)
zone(ax, 690, 392, 290, 358, "sheet", "Boys vs girls: South", "Top 5 in the region, by gap")
db = so[~so.State.isin(small)].head(5).copy(); db["gap"] = db.Sec_Dropout_Boys - db.Sec_Dropout_Girls; db = db.sort_values("gap", ascending=False).reset_index(drop=True)
X = lambda v: 806 + (v - 3) * 7.8
for j, r in db.iterrows():
    y = 492 + j * 48
    ax.text(797, y, r.State, fontsize=9, ha="right", va="center", fontweight="bold" if r.Code == "KA" else "normal")
    ax.plot([X(r.Sec_Dropout_Girls), X(r.Sec_Dropout_Boys)], [y, y], color="#CBD5E1", lw=4, zorder=2)
    ax.add_patch(Circle((X(r.Sec_Dropout_Girls), y), 7, fc=GIRLS, ec="white", zorder=4)); ax.add_patch(Circle((X(r.Sec_Dropout_Boys), y), 7, fc=BOYS, ec="white", zorder=4))
zone(ax, 980, 82, 220, 668, "filter", "Control panel")
control(ax, 138, "Level", "Secondary"); pin(ax, 1186, 138, "E7"); control(ax, 210, "Gender", "Total"); pin(ax, 1186, 210, "E7")
control(ax, 282, "Region", "South", True); pin(ax, 1186, 282, "E5"); control(ax, 354, "Find your state", "Karnataka", True); pin(ax, 1186, 354, "E6")
zone(ax, 986, 420, 208, 126, "legend", "Legends")
for k in range(40): ax.add_patch(Rectangle((1002 + k * 4.4, 462), 4.6, 14, fc=CMAP(k / 39), ec="none"))
ax.text(1002, 489, "0%", fontsize=9, va="center"); ax.text(1178, 489, "20%", fontsize=9, va="center", ha="right")
for x, c, l in [(1007, BOYS, "Boys"), (1062, GIRLS, "Girls"), (1118, FLAG, "Flagged")]:
    ax.add_patch(Circle((x, 520), 7, fc=c, ec="none")); ax.text(x + 10, 520, l, fontsize=9.2, va="center")
zone(ax, 986, 552, 208, 128, "text", "How to use", "Pick a region, then a state.\nUse ← All regions to go\nback. Grey = read with care.")
ax.add_patch(rough(FancyBboxPatch((1000, 692), 180, 42, boxstyle="round,pad=0,rounding_size=12", fc=NAVY, ec=NAVY)))
ax.text(1090, 713, "← National picture", fontsize=11, color="white", fontweight="bold", ha="center", va="center")
box(ax, 5, 755, 1190, 40, "text"); ax.text(18, 776, "Source: UDISE+ 2025-26, Table 6.13; Rajya Sabha Q1131 for earlier years. India is left out of the map and the bars.", fontsize=9.8, color=GREY, va="center")
fig.savefig(OUT / "sketch2_dashboard2_in_use.png", facecolor="white"); plt.close(fig)

# ================================================= Sketch 3: drill-down
def strip(w, h):
    fig = plt.figure(figsize=(w, h), dpi=220); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, w * 100); ax.set_ylim(h * 100, 0); ax.axis("off"); return fig, ax
fig, ax = strip(7.1, 3.95)
def panel(x, w, t, crumb):
    ax.add_patch(rough(Rectangle((x, 4), w, 384, fc="white", ec=INK, lw=1.2)))
    ax.add_patch(Rectangle((x + 4, 8), w - 8, 25, fc=NAVY)); ax.text(x + 11, 21, t, fontsize=9.6, color="white", fontweight="bold", va="center")
    ax.text(x + 11, 45, crumb, fontsize=8.3, color=PURPLE, va="center", fontweight="bold")
panel(4, 262, "1. All regions (start)", "All regions")
order = st.groupby("Region")[V].apply(lambda s: (s > 9.5).sum()).sort_values(ascending=False, kind="stable")
order = sorted(order.items(), key=lambda t: (-t[1], -st[st.Region == t[0]][V].max()))
sx = lambda v: 78 + v * 6.9
for i, (R, n) in enumerate(order):
    y = 82 + i * 38; g = st[st.Region == R]
    if R == "South": ax.add_patch(Rectangle((8, y - 17), 254, 34, fc="#FFF1F0", ec=HOT, lw=1.3))
    ax.text(72, y, R, fontsize=8.8, ha="right", va="center", fontweight="bold" if R == "South" else "normal")
    ax.plot([sx(0), sx(19)], [y, y], color="#E5E7EB", lw=1, zorder=1)
    for _, r in g.iterrows(): ax.add_patch(Circle((sx(r[V]), y), 4.6, fc=FLAG if r.State in small else P3, ec="white", lw=.6, zorder=3, alpha=.9))
    ax.text(257, y, f"{n} of {len(g)}", fontsize=8.6, ha="right", va="center", fontweight="bold")
ax.plot([sx(9.5)] * 2, [62, 336], color=INK, ls="--", lw=.9); ax.text(sx(9.5), 345, "India 9.5", fontsize=8.2, ha="center", va="center")
ax.text(257, 60, "above India", fontsize=7.8, ha="right", va="center", color=GREY)
ax.text(135, 372, "Each dot is one State/UT. Click a row.", fontsize=8.5, ha="center", va="center", color=GREY)
iS = [R for R, _ in order].index("South"); cursor(ax, 214, 82 + iS * 38 + 3, .75)
panel(280, 204, "2. One region", "All regions  ›  South")
for i, r in so.iterrows():
    y = 74 + i * 43; w = 128 * r[V] / 18.1; on = r.Code == "KA"
    ax.text(291, y - 2, r.State, fontsize=8.6, va="bottom", fontweight="bold" if on else "normal", zorder=6, bbox=dict(fc="white", ec="none", pad=.4))
    ax.add_patch(rough(Rectangle((291, y), w, 17, fc=P3 if on else P1, ec=HOT if on else "none", lw=1.6 if on else 0))); ax.text(291 + w + 5, y + 9, f"{r[V]}", fontsize=8.8, va="center", fontweight="bold")
xi = 291 + 128 * 9.5 / 18.1; ax.plot([xi] * 2, [70, 336], color=INK, ls="--", lw=.9); ax.text(xi, 345, "India 9.5", fontsize=8.2, ha="center", va="center")
ax.text(382, 372, "Click a state.", fontsize=8.5, ha="center", va="center", color=GREY); cursor(ax, 400, 80, .75)
panel(498, 208, "3. One state", "All regions  ›  South  ›  Karnataka")
ax.text(509, 68, "Dropout by level, 2025-26", fontsize=8.6, color=GREY, va="center")
for i, l in enumerate(LEVELS[::-1]):
    y = 88 + i * 80; ax.text(509, y, l, fontsize=8.8, va="center", fontweight="bold")
    for k, (g, c) in enumerate([("Boys", BOYS), ("Girls", GIRLS)]):
        v = val("Karnataka", l, g); w = 128 * v / 22
        ax.text(537, y + 19 + k * 22, g, fontsize=8.2, ha="right", va="center")
        if v: ax.add_patch(rough(Rectangle((541, y + 10 + k * 22), w, 17, fc=c, ec="none")))
        ax.text(541 + w + 5, y + 19 + k * 22, f"{v}" if v else "0.0, flagged grey", fontsize=8.8, va="center", fontweight="bold" if v else "normal", color=INK if v else GREY)
ax.text(602, 346, "The loss is almost all in Classes 9-10", fontsize=8.6, ha="center", va="center", color=P3, fontweight="bold")
ax.text(602, 372, "Profile card and trend update too.", fontsize=8.5, ha="center", va="center", color=GREY)
arrow(ax, (267, 196), (279, 196)); arrow(ax, (485, 196), (497, 196))
fig.savefig(OUT / "sketch3_drill_down.png", facecolor="white"); plt.close(fig)

# ================================================= Sketch 4: tooltips and pop-up
fig, ax = strip(7.1, 3.75)
ax.text(4, 12, "Hover: a normal value", fontsize=9.6, fontweight="bold", color=NAVY, va="center")
tipbox(ax, 6, 26, 208, 150)
ax.text(16, 42, "Gujarat", fontsize=10.5, fontweight="bold", color=P3, va="center", zorder=16)
gj = st[st.Code == "GJ"].iloc[0]; assert (gj[V], gj.Sec_Dropout_Boys, gj.Sec_Dropout_Girls) == (15.7, 17.6, 13.3)
ax.text(16, 76, "15.7% of secondary students left\nschool in 2025-26. 4th highest of 36.\nBoys 17.6, girls 13.3.", fontsize=8.6, va="center", zorder=16, linespacing=1.3)
gs = series("Gujarat", "Secondary"); gx = [34, 86, 138, 190]; gy = [157 - (v - 14) * 2.9 for v in gs]
ax.plot(gx, gy, color=P3, lw=2, marker="o", ms=4, zorder=17)
for x, y, v in zip(gx, gy, gs): ax.text(x, y - 10, f"{v}", fontsize=8, ha="center", va="center", zorder=17)
ax.text(112, 168, "2022-23 to 2025-26", fontsize=7.8, ha="center", va="center", color=GREY, zorder=17)
ax.text(4, 200, "Hover: a flagged value", fontsize=9.6, fontweight="bold", color=NAVY, va="center")
tipbox(ax, 6, 214, 208, 148)
ax.text(16, 230, "Lakshadweep", fontsize=10.5, fontweight="bold", color=GREY, va="center", zorder=16)
ax.text(16, 262, "2.6% of secondary students left\nschool in 2025-26.\nBoys 0.4, girls 4.8.", fontsize=8.6, va="center", zorder=16, linespacing=1.3)
ax.add_patch(Rectangle((14, 290), 192, 64, fc="#F3F4F6", ec=LINE, lw=.8, zorder=16))
ax.text(22, 322, "Read with care: under 100,000\nstudents in total, so a few children\ncan change the rate a lot.", fontsize=8.5, va="center", zorder=17, linespacing=1.3, color=INK)
ax.text(236, 12, "Click: the “Read with care” pop-up opens over the dashboard", fontsize=9.6, fontweight="bold", color=NAVY, va="center")
ax.add_patch(rough(Rectangle((236, 26), 468, 338, fc="#E9EBEF", ec=INK, lw=1.2)))
for x, y, w, h in [(242, 32, 456, 30), (242, 68, 118, 262), (366, 68, 96, 262), (468, 68, 130, 126), (468, 200, 130, 130), (604, 68, 94, 262), (242, 336, 456, 22)]:
    ax.add_patch(Rectangle((x, y), w, h, fc="#DDE0E5", ec="#C8CCD3", lw=.8))
tipbox(ax, 286, 78, 366, 236)
ax.text(300, 98, "Read with care: what grey means", fontsize=11, fontweight="bold", color=NAVY, va="center", zorder=16)
ax.add_patch(Circle((634, 97), 10, fc="white", ec=INK, lw=1.1, zorder=16)); ax.text(634, 97.5, "✕", fontsize=8.5, ha="center", va="center", zorder=17, family="DejaVu Sans")
for i, (a, b) in enumerate([("Exactly 0.0%", "An official value, but unlikely to mean that\nnobody left. 19 values in 2025-26."),
                            ("Very small UTs", "Fewer than 100,000 students, so rates jump\naround. 3 UTs."),
                            ("Big swings", "More than 10 points in one year. Probably a\nreporting change. 4 States/UTs."),
                            ("Retention of 100", "Published values stop at 100, so read it as\n“100 or more”. 17 values.")]):
    y = 134 + i * 45
    ax.add_patch(Circle((307, y), 6, fc=FLAG, ec="none", zorder=16)); ax.text(320, y, a, fontsize=9, fontweight="bold", va="center", zorder=16); ax.text(418, y, b, fontsize=8.6, va="center", zorder=16, linespacing=1.2)
cursor(ax, 640, 104, .75)
fig.savefig(OUT / "sketch4_tooltips_and_popup.png", facecolor="white"); plt.close(fig)

# ================================================= Sketch 5: target slider
fig, ax = strip(7.1, 3.35)
for k, t in enumerate([9.5, 5.0]):
    x0 = 4 + k * 356; n = int((st[V] > t).sum())
    ax.add_patch(rough(Rectangle((x0, 4), 346, 326, fc="white", ec=INK, lw=1.2)))
    ax.text(x0 + 12, 22, "Set your target", fontsize=9.4, fontweight="bold", va="center")
    a, b = x0 + 108, x0 + 284; kx = a + (b - a) * t / 20
    ax.plot([a, b], [22, 22], color="#9CC4EE", lw=4, solid_capstyle="round"); ax.plot([a, kx], [22, 22], color="#1E88E5", lw=4, solid_capstyle="round")
    ax.add_patch(Circle((kx, 22), 8, fc="white", ec=HOT if k else "#1E88E5", lw=2.4, zorder=5)); ax.text(x0 + 336, 22, f"{t}%", fontsize=10.5, fontweight="bold", va="center", ha="right", color=HOT if k else INK)
    ax.text(x0 + 173, 52, f"{n} of 36 States/UTs are above the target", fontsize=11, fontweight="bold", color=P3, ha="center", va="center")
    SX = lambda v: x0 + 40 + (v - 5) / 33 * 292; SY = lambda v: 292 - v / 19 * 215
    for _, r in st.iterrows():
        up = r[V] > t
        ax.add_patch(Circle((SX(r.PTR), SY(r[V])), 5.2, fc=FLAG if r.State in small else (P3 if up else "#E3DAF3"), ec="white" if up else P2, lw=.7, zorder=4))
    ax.plot([SX(5), SX(38)], [SY(t)] * 2, color=HOT, lw=1.8, zorder=3); ax.text(SX(38), SY(t) + 9, f"target {t}%", fontsize=8.6, color=HOT, ha="right", va="center", fontweight="bold")
    ax.plot([SX(5), SX(5), SX(38)], [SY(19), SY(0), SY(0)], color=LINE, lw=1)
    for v in (0, 10): ax.text(SX(5) - 5, SY(v), f"{v}", fontsize=8, ha="right", va="center", color=GREY)
    ax.text(x0 + 186, 314, "Pupil-teacher ratio →", fontsize=8.8, ha="center", va="center", color=GREY)
    ax.text(x0 + 12, 190, "Secondary dropout, % →", fontsize=8.8, rotation=90, ha="center", va="center", color=GREY)
cursor(ax, 4 + 356 + 108 + 176 * 5 / 20 - 2, 26, .75)
fig.savefig(OUT / "sketch5_target_slider.png", facecolor="white"); plt.close(fig)
print("Saved 5 sketches to", OUT)
