from __future__ import annotations

import csv
import math
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = DATA / "vccint_ngspice_sweep.csv"
NGSPICE = "ngspice"

VIN_VALUES = (10.8, 12.0, 13.2)
LOAD_VALUES = (30.0, 50.0, 60.0)
CAP_VALUES = (("COUT-A", 2200.0, 1500.0), ("COUT-B", 3300.0, 2200.0))
STEPS = (
    ("LT-000", 30.0, 50.0, 1e-6),
    ("LT-001", 50.0, 60.0, 1e-6),
    ("LT-002", 60.0, 50.0, 1e-6),
    ("LT-003", 40.0, 60.0, 1e-6),
    ("LT-004", 30.0, 60.0, 100e-9),
)


def write_netlist(path: Path, vin: float, cout_uF: float, step: tuple[str, float, float, float]) -> None:
    step_id, initial, final, edge = step
    # Fixed nominal duty ratio. This intentionally models an open-loop averaged power stage.
    duty = 0.85 / 12.0
    vavg = vin * duty
    text = f"""* VCCINT averaged two-phase sweep case {step_id}
.param VIN={vin}
.param VAVG={vavg}
.param LPH=0.27u
.param COUT={cout_uF}u
.param ESR=1m
V_A sa 0 {{VAVG}}
V_B sb 0 {{VAVG}}
L_A sa pa {{LPH}}
L_B sb pb {{LPH}}
R_A pa out 1m
R_B pb out 1m
C_ESR out cout_int {{COUT}}
R_ESR cout_int 0 {{ESR}}
I_LOAD out 0 PWL(0 {initial} 1m {initial} 1.000001m {final} 2m {final})
.options method=gear reltol=1e-4 abstol=1e-9 vntol=1e-6
.tran 1u 2m
.control
run
meas tran v_pre FIND v(out) AT=0.999m
meas tran v_post FIND v(out) AT=1.001m
meas tran v_min MIN v(out) FROM=1m TO=1.2m
meas tran v_max MAX v(out) FROM=1m TO=1.2m
meas tran ia_pre FIND i(L_A) AT=0.999m
meas tran ib_pre FIND i(L_B) AT=0.999m
meas tran ia_post FIND i(L_A) AT=1.001m
meas tran ib_post FIND i(L_B) AT=1.001m
wrdata result.csv time v(out) i(L_A) i(L_B)
quit
.endc
.end
"""
    path.write_text(text, encoding="ascii")


def run_case(vin: float, cap_name: str, cap_nom: float, cap_eff: float, step: tuple[str, float, float, float]) -> dict[str, object]:
    with tempfile.TemporaryDirectory(prefix="vccint-ngspice-") as tmp:
        work = Path(tmp)
        cir = work / "case.cir"
        write_netlist(cir, vin, cap_nom, step)
        result = subprocess.run(
            ["conda", "run", "-n", "spice", "ngspice", "-b", "-o", "run.log", "case.cir"],
            cwd=work,
            capture_output=True,
            text=True,
            timeout=60,
        )
        log_path = work / "run.log"
        output = result.stdout + result.stderr
        if log_path.exists():
            output += log_path.read_text(encoding="utf-8", errors="replace")
        if result.returncode != 0:
            raise RuntimeError(f"NGSpice failed for {vin}, {cap_name}, {step[0]}\\n{output[-2000:]}")
        measurements: dict[str, float] = {}
        for line in output.splitlines():
            parts = line.strip().replace('=', ' ').split()
            if len(parts) >= 2 and parts[0].lower() in {'v_pre', 'v_post', 'v_min', 'v_max', 'ia_pre', 'ib_pre', 'ia_post', 'ib_post'}:
                try:
                    measurements[parts[0].lower()] = float(parts[1])
                except ValueError:
                    pass
        if "v_pre" not in measurements:
            raise RuntimeError(f"Measurements missing for {vin}, {cap_name}, {step[0]}\\n{output[-2000:]}")
        return {
            "vin_V": vin,
            "cap_config": cap_name,
            "cap_nominal_uF": cap_nom,
            "cap_effective_uF": cap_eff,
            "step_id": step[0],
            "load_initial_A": step[1],
            "load_final_A": step[2],
            "edge_s": step[3],
            **measurements,
        }


def main() -> None:
    if not Path(r"C:\Users\Ashin\miniforge3\envs\spice\Library\bin\ngspice.exe").exists():
        raise FileNotFoundError("Conda environment spice with ngspice is required")
    rows = []
    for vin in VIN_VALUES:
        for cap_name, cap_nom, cap_eff in CAP_VALUES:
            for step in STEPS:
                rows.append(run_case(vin, cap_name, cap_nom, cap_eff, step))
                print(vin, cap_name, step[0], flush=True)
    fields = list(rows[0])
    with OUT.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    summary = DATA / "vccint_ngspice_sweep_summary.md"
    with summary.open("w", encoding="utf-8") as handle:
        handle.write("# NGSpice averaged-model sweep summary\\n\\n")
        handle.write("Model scope: fixed nominal duty ratio, two ideal averaged phases, 1 mΩ phase resistance, no IC control loop. Results are `simulated, averaged equivalent model`.\\n\\n")
        handle.write("| VIN | COUT | Step | Vpre | Vpost | Vmin | Vmax | Phase A post | Phase B post |\\n|---:|---|---|---:|---:|---:|---:|---:|---:|\\n")
        for row in rows:
            handle.write(f"| {row['vin_V']:.1f} V | {row['cap_config']} | {row['step_id']} | {row['v_pre']:.6f} V | {row['v_post']:.6f} V | {row['v_min']:.6f} V | {row['v_max']:.6f} V | {row['ia_post']:.3f} A | {row['ib_post']:.3f} A |\\n")
    print(f"Wrote {len(rows)} cases to {OUT}")


if __name__ == "__main__":
    main()
