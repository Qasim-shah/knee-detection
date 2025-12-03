#!/usr/bin/env python3
"""Run the full pipeline on synthetic data and save outputs."""
import os
import sys
from pathlib import Path

# Add src to path so we can import bkl
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "src"))

from bkl.cli import main

if __name__ == "__main__":
    # Set up args for demo mode
    sys.argv = [
        "run_demo.py",
        "--demo",
        "--out", str(root / "outputs"),
    ]
    print(f"Running demo with outputs in: {root / 'outputs'}")
    main()
    print("Done! Check outputs/ for results.")
