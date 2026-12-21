from pathlib import Path
import csv
import sys
import matplotlib.pyplot as plt

SKILL_SCRIPTS = Path(r"C:\Users\Ashin\.copilot\skills\engineering-report-generator\scripts")
sys.path.insert(0, str(SKILL_SCRIPTS))
import sci_style as ss

ROOT = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader((ROOT / "data" / "vccint_ngspice_sweep.csv").open(encoding="utf-8-sig")))
rows = [r for r in rows if r["step_id"] == "LT-001"]
vin = [float(r["vin_V"]) for r in rows if r["cap_config"] == "COUT-A"]
ss.apply("double")
fig, ax = plt.subplots(figsize=ss.figsize("double", ratio=0.58))
for cap, color, style in [("COUT-A", ss.OKABE_ITO["blue"], "-"), ("COUT-B", ss.OKABE_ITO["vermillion"], "--")]:
    subset = [r for r in rows if r["cap_config"] == cap]
    x = [float(r["vin_V"]) for r in subset]
    vmin = [float(r["v_min"]) for r in subset]
    vmax = [float(r["v_max"]) for r in subset]
    ax.plot(x, vmin, color=color, linestyle=style, marker="o", label=f"{cap}: VOUT minimum")
    ax.plot(x, vmax, color=color, linestyle=style, marker="s", fillstyle="none", label=f"{cap}: VOUT maximum")
ax.axhline(0.85, color=ss.OKABE_ITO["black"], linestyle=":", label="target: 0.85 V")
ax.set_xlabel("Input voltage (V)")
ax.set_ylabel("VOUT during 50 A to 60 A step (V)")
ax.set_xticks([10.8, 12.0, 13.2])
ax.legend(loc="best")
ss.style_axes(ax)
ss.save(fig, ROOT / "figures" / "F-004_input_corner_load_step.pdf", also_png=True)
plt.close(fig)
