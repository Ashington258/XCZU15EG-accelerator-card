from pathlib import Path
import sys
import numpy as np
import matplotlib.pyplot as plt

SKILL_SCRIPTS = Path(r"C:\Users\Ashin\.copilot\skills\engineering-report-generator\scripts")
sys.path.insert(0, str(SKILL_SCRIPTS))
import sci_style as ss

ROOT = Path(__file__).resolve().parents[1]
data = np.loadtxt(ROOT / "data" / "vccint_two_phase_averaged.csv")
t = data[:, 0] * 1e3
vout = data[:, 3]
ia = data[:, 5]
ib = data[:, 7]
out = ROOT / "figures"
out.mkdir(parents=True, exist_ok=True)

ss.apply("double")
fig, axes = plt.subplots(2, 1, figsize=ss.figsize("double", ratio=0.78), sharex=True)
axes[0].plot(t, vout, color=ss.OKABE_ITO["blue"], label="simulated: VOUT")
axes[0].axhline(0.85, color=ss.OKABE_ITO["orange"], linestyle="--", label="target: 0.85 V")
axes[0].axvline(2.0, color=ss.OKABE_ITO["black"], linestyle=":", label="load step: 50 A to 60 A")
axes[0].set_ylabel("VOUT (V)")
axes[0].legend(loc="best")
axes[1].plot(t, ia, color=ss.OKABE_ITO["green"], label="simulated: phase A")
axes[1].plot(t, ib, color=ss.OKABE_ITO["vermillion"], linestyle="--", label="simulated: phase B")
axes[1].axvline(2.0, color=ss.OKABE_ITO["black"], linestyle=":")
axes[1].set_xlabel("Time (ms)")
axes[1].set_ylabel("Phase current (A)")
axes[1].legend(loc="best")
for ax in axes:
    ss.style_axes(ax)
fig.suptitle("VCCINT averaged two-phase load-step simulation")
fig.tight_layout()
ss.save(fig, out / "F-003_averaged_load_step.pdf", also_png=True)
plt.close(fig)
