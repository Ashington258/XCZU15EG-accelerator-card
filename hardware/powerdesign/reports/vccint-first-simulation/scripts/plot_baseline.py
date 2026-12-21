from pathlib import Path
import csv
import sys
import matplotlib.pyplot as plt

SKILL_SCRIPTS = Path(r"C:\Users\Ashin\.copilot\skills\engineering-report-generator\scripts")
sys.path.insert(0, str(SKILL_SCRIPTS))
import sci_style as ss

ROOT = Path(__file__).resolve().parents[1]
with (ROOT / "data" / "vccint_calculated_baseline.csv").open(newline="", encoding="utf-8") as handle:
    data = list(csv.DictReader(handle))
for row in data:
    for key in row:
        if key != "evidence":
            row[key] = float(row[key])
out = ROOT / "figures"
out.mkdir(parents=True, exist_ok=True)

ss.apply("double")
fig, ax = plt.subplots(figsize=ss.figsize("double", ratio=0.52))
for fsw in sorted({row["frequency_khz"] for row in data}):
    group = sorted((row for row in data if row["frequency_khz"] == fsw), key=lambda row: row["output_current_A"])
    ax.plot([row["output_current_A"] for row in group], [row["inductor_ripple_A"] for row in group], marker="o", label=f"{int(fsw)} kHz")
ax.set_xlabel("Total output current, $I_{OUT}$ (A)")
ax.set_ylabel("Per-phase inductor ripple current (A p-p)")
ax.set_title("Calculated VCCINT inductor ripple baseline")
ax.legend(title="Switching frequency")
ss.style_axes(ax)
ss.save(fig, out / "F-001_inductor_ripple_baseline.pdf", also_png=True)
plt.close(fig)

fig, ax = plt.subplots(figsize=ss.figsize("double", ratio=0.52))
subset = sorted((row for row in data if row["frequency_khz"] in [325, 375, 450, 550] and row["output_current_A"] == 60), key=lambda row: row["frequency_khz"])
ax.plot([row["frequency_khz"] for row in subset], [row["ripple_percent"] for row in subset], marker="s", color=ss.OKABE_ITO["blue"], label="calculated")
ax.set_xlabel("Switching frequency (kHz)")
ax.set_ylabel("Inductor ripple / phase current (%)")
ax.set_title("Calculated ripple ratio at 60 A total output")
ax.legend()
ss.style_axes(ax)
ss.save(fig, out / "F-002_ripple_ratio_60A.pdf", also_png=True)
plt.close(fig)
