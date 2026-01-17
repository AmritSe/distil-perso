from __future__ import annotations
import sys, subprocess, os, pathlib

APPS = [
    "apps/01_ingest_and_cluster.py",
    "apps/02_c_llm_extract.py",
    "apps/03_canonicalize_and_dedup.py",
    "apps/04_user_model.py",
    "apps/05_planner.py",
    "apps/06_realizer.py",
    "apps/07_evaluation.py",
]

def main():
    if len(sys.argv) < 2:
        print("Usage: python tools/run_app.py <app_number 1-7>")
        for i,a in enumerate(APPS, start=1):
            print(f"  {i}: {a}")
        raise SystemExit(1)
    i = int(sys.argv[1])
    app = APPS[i-1]
    cmd = ["streamlit", "run", app]
    os.execvp(cmd[0], cmd)

if __name__ == "__main__":
    main()
