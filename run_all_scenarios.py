"""Run all ADMIS Threat Scenarios Preview demos."""
from pathlib import Path
import runpy

root = Path(__file__).resolve().parent
examples = [
    "01_data_exfiltration_guard.py",
    "02_admin_impersonation_guard.py",
    "03_multi_signal_threat_guard.py",
    "04_untrusted_agent_guard.py",
    "05_autonomous_finance_guard.py",
]

for idx, example in enumerate(examples, start=1):
    path = root / "examples" / example
    print("\n" + "=" * 72)
    print(f"Scenario {idx}: {example}")
    print("=" * 72)
    runpy.run_path(str(path), run_name="__main__")
