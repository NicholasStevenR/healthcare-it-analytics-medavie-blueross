"""
Medavie Blue Cross Project 2: Dental Benefits Utilization Analytics
XmR (monthly dental claims volume) + p-chart (preventive service utilization rate)
Author: Nicholas Steven | github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE   = "#1F4E79"
ORANGE = "#E36C09"
TEAL   = "#00B0A8"
RED    = "#C00000"
LGREY  = "#F2F2F2"

np.random.seed(83)

def dental_volume_xmr(n=24):
    base  = 42420.0
    noise = np.random.normal(0, 620, n)
    x = base + noise
    x[3]  = 19400.0   # COVID dental clinic closure
    x[12] = 58400.0   # post-lockdown catch-up surge
    x[20] = 56800.0   # Canadian Dental Care Plan expansion
    mr     = np.abs(np.diff(x))
    mr_bar = mr.mean()
    x_bar  = x.mean()
    sigma  = mr_bar / 1.128
    ucl    = x_bar + 3 * sigma
    lcl    = max(0.0, x_bar - 3 * sigma)
    return x, x_bar, ucl, lcl

def preventive_pchart(n=24):
    p_bar = 0.642
    ni    = 800
    ucl   = p_bar + 3 * np.sqrt(p_bar * (1 - p_bar) / ni)
    lcl   = max(0.0, p_bar - 3 * np.sqrt(p_bar * (1 - p_bar) / ni))
    base  = np.random.normal(p_bar, 0.003, n)
    p     = np.clip(base, p_bar - 0.012, p_bar + 0.012)
    p[3]  = 0.574   # COVID closure — preventive deferred
    p[13] = 0.718   # patient recall campaign + CDCP expansion
    p[21] = 0.568   # provider fee schedule dispute — reduced access
    return p, p_bar, ucl, lcl

def plot_charts():
    months = [f"M{i+1}" for i in range(24)]
    x_vals, x_bar, ucl_x, lcl_x = dental_volume_xmr()
    p_vals, p_bar, ucl_p, lcl_p = preventive_pchart()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor("white")

    # Left: Dental Claims Volume XmR
    ax1.set_facecolor(LGREY)
    ax1.plot(range(24), x_vals / 1000, color=BLUE, marker="o", markersize=4, linewidth=1.6, zorder=3)
    ax1.axhline(x_bar / 1000, color=TEAL, linestyle="--", linewidth=1.2, label=f"X-bar={x_bar/1000:.1f}K")
    ax1.axhline(ucl_x / 1000, color=RED,  linestyle=":",  linewidth=1.2, label=f"UCL={ucl_x/1000:.1f}K")
    ax1.axhline(lcl_x / 1000, color=RED,  linestyle=":",  linewidth=1.2, label=f"LCL={lcl_x/1000:.1f}K")

    ooc = [i for i in range(24) if x_vals[i] > ucl_x or x_vals[i] < lcl_x]
    for i in ooc:
        ax1.plot(i, x_vals[i] / 1000, "o", color=ORANGE, markersize=9, zorder=4)

    ann = {3: "COVID Clinic\nClosure", 12: "Post-Lockdown\nCatch-Up", 20: "CDCP\nExpansion"}
    for i, lbl in ann.items():
        offset = 10 if x_vals[i] > x_bar else -28
        ax1.annotate(lbl, (i, x_vals[i] / 1000), textcoords="offset points",
                     xytext=(0, offset), fontsize=6.5, ha="center", color=ORANGE, fontweight="bold")

    cats   = ["Preventive\n38.4%", "Restorative\n28.4%", "Prostho.\n18.4%", "Ortho.\n14.8%"]
    c_vals = [38.4, 28.4, 18.4, 14.8]
    c_col  = [BLUE, TEAL, ORANGE, RED]
    for j, (lbl, val, col) in enumerate(zip(cats, c_vals, c_col)):
        ax1.bar(14.8 + j * 2.1, val * 0.06, 1.6, bottom=lcl_x / 1000 + 0.5,
                color=col, alpha=0.82, zorder=3)
        ax1.text(14.8 + j * 2.1, lcl_x / 1000 + 0.5 + val * 0.06 + 0.2, lbl.split("\n")[1],
                 ha="center", fontsize=5.5, fontweight="bold")
        ax1.text(14.8 + j * 2.1, lcl_x / 1000 - 1.2, lbl.split("\n")[0], ha="center", fontsize=5.5, color=col)

    ax1.set_xticks(range(24))
    ax1.set_xticklabels(months, fontsize=6.5, rotation=45)
    ax1.set_ylabel("Dental Benefit Claims Processed per Month (thousands)", fontsize=8)
    ax1.set_title("Dental Claims Volume XmR\n(X-bar=42.4K | COVID Closure -54.3% | Catch-Up +37.7% | CDCP Expansion +33.9%)", fontsize=9, fontweight="bold", color=BLUE)
    ax1.legend(fontsize=7)
    ax1.grid(axis="y", alpha=0.4)
    ax1.tick_params(axis="y", labelsize=8)

    # Right: Preventive Utilization p-chart
    ax2.set_facecolor(LGREY)
    ax2.plot(range(24), p_vals * 100, color=BLUE, marker="o", markersize=4, linewidth=1.6, zorder=3)
    ax2.axhline(p_bar * 100, color=TEAL, linestyle="--", linewidth=1.2, label=f"p-bar={p_bar*100:.1f}%")
    ax2.axhline(ucl_p * 100, color=RED,  linestyle=":",  linewidth=1.2, label=f"UCL={ucl_p*100:.1f}%")
    ax2.axhline(lcl_p * 100, color=RED,  linestyle=":",  linewidth=1.2, label=f"LCL={lcl_p*100:.1f}%")

    ooc_p = [i for i in range(24) if p_vals[i] > ucl_p or p_vals[i] < lcl_p]
    for i in ooc_p:
        ax2.plot(i, p_vals[i] * 100, "o", color=ORANGE, markersize=9, zorder=4)

    ann_p = {3: "COVID\nPreventive Deferred", 13: "Recall Campaign\n+ CDCP", 21: "Provider Fee\nDispute"}
    for i, lbl in ann_p.items():
        offset = 12 if p_vals[i] > p_bar else -28
        ax2.annotate(lbl, (i, p_vals[i] * 100), textcoords="offset points",
                     xytext=(0, offset), fontsize=6.5, ha="center", color=ORANGE, fontweight="bold")

    ax2.set_xticks(range(24))
    ax2.set_xticklabels(months, fontsize=6.5, rotation=45)
    ax2.set_ylabel("Eligible Members Using Preventive Dental Services (%)", fontsize=8)
    ax2.set_title("Preventive Dental Utilization p-Chart\n(p-bar=64.2% | Recall Campaign +7.6pp | COVID -6.8pp | CDA Preventive Care Benchmark)", fontsize=9, fontweight="bold", color=BLUE)
    ax2.legend(fontsize=7, loc="lower right")
    ax2.grid(axis="y", alpha=0.4)
    ax2.tick_params(axis="y", labelsize=8)

    fig.text(0.5, 0.01, "Nicholas Steven - github.com/nicholasstevenr",
             ha="center", fontsize=7, color="#888888", style="italic")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    out = "/sessions/focused-epic-turing/mnt/job application/Applications/MedavieBlueross/chart_p2.png"
    plt.savefig(out, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  Saved: {out}")

if __name__ == "__main__":
    plot_charts()
