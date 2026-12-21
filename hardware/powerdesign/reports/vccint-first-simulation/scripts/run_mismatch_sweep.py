from __future__ import annotations

import csv
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "vccint_ngspice_mismatch.csv"

CASES = (
    ("nominal", 1.0, 1.0, 1.0, 1.0),
    ("A_L_plus10_B_L_minus10", 1.1, 0.9, 1.0, 1.0),
    ("A_L_minus10_B_L_plus10", 0.9, 1.1, 1.0, 1.0),
    ("A_DCR_plus10_B_DCR_minus10", 1.0, 1.0, 1.1, 0.9),
    ("A_DCR_minus10_B_DCR_plus10", 1.0, 1.0, 0.9, 1.1),
    ("A_high_L_high_DCR", 1.1, 0.9, 1.1, 0.9),
    ("A_low_L_low_DCR", 0.9, 1.1, 0.9, 1.1),
    ("A_high_L_low_DCR", 1.1, 0.9, 0.9, 1.1),
    ("A_low_L_high_DCR", 0.9, 1.1, 1.1, 0.9),
)


def run_case(name: str, la: float, lb: float, ra: float, rb: float) -> dict[str, object]:
    with tempfile.TemporaryDirectory(prefix="vccint-mismatch-") as tmp:
        work = Path(tmp)
        (work / "case.cir").write_text(f"""* VCCINT two-phase mismatch case {name}
.param VAVG=0.85
V_A sa 0 {{VAVG}}
V_B sb 0 {{VAVG}}
L_A sa pa {{0.27u*{la}}}
L_B sb pb {{0.27u*{lb}}}
R_A pa out {{1m*{ra}}}
R_B pb out {{1m*{rb}}}
C_ESR out cout_int 2200u
R_ESR cout_int 0 1m
I_LOAD out 0 60
.options method=gear reltol=1e-4 abstol=1e-9 vntol=1e-6
.tran 1u 2m
.control
run
meas tran ia FIND i(L_A) AT=1.999m
meas tran ib FIND i(L_B) AT=1.999m
meas tran vout FIND v(out) AT=1.999m
wrdata result.csv time v(out) i(L_A) i(L_B)
quit
.endc
.end
""", encoding="ascii")
        result = subprocess.run(["conda", "run", "-n", "spice", "ngspice", "-b", "-o", "run.log", "case.cir"], cwd=work, capture_output=True, text=True, timeout=60)
        output = result.stdout + result.stderr
        log = work / "run.log"
        if log.exists():
            output += log.read_text(encoding="utf-8", errors="replace")
        values = {}
        for line in output.splitlines():
            parts = line.strip().replace("=", " ").split()
            if len(parts) >= 2 and parts[0].lower() in {"ia", "ib", "vout"}:
                values[parts[0].lower()] = float(parts[1])
        if set(values) != {"ia", "ib", "vout"}:
            raise RuntimeError(output[-2000:])
        return {"case": name, "L_A_factor": la, "L_B_factor": lb, "DCR_A_factor": ra, "DCR_B_factor": rb, **values, "sharing_error_percent": abs(values["ia"]-values["ib"])/((values["ia"]+values["ib"])/2)*100}


def main() -> None:
    rows = [run_case(*case) for case in CASES]
    with OUT.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} mismatch cases to {OUT}")


if __name__ == "__main__":
    main()
