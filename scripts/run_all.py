"""Runs every script and writes the figure. Takes about half a minute."""
import runpy, pathlib, os
os.chdir(pathlib.Path(__file__).parent)
pathlib.Path("../output").mkdir(exist_ok=True)
for s in ["model1_calibration.py", "model1_entity_size.py", "section3_retention_and_aggregation.py",
          "section3_defect_severity.py", "section4_vasicek_tail.py", "section4_second_best.py",
          "section6_joint_care.py", "section6_finite_groups.py", "section6_equilibria.py",
          "section6_deployment.py", "figure1_retention.py"]:
    print(f"\n=== {s} ===")
    runpy.run_path(s, run_name="__main__")
