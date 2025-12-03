import argparse
import logging
import os
import sys

import pandas as pd

from . import cleaning, features, io, knee, visualize
from .config import explain_available_datasets
from .logutils import configure_logging, log_event


def _load(args) -> pd.DataFrame:
    if args.demo:
        return _demo_data()
    if args.dataset == "generic_csv":
        label = args.dataset_label or "generic_csv"
        return io.load_generic_csv(args.path, dataset_name=label, config_path=args.config)
    return io.load_dataset(args.dataset, args.path, config_path=args.config, limit=args.limit)


def _demo_data(n_cells=5, n_cycles=400):
    import numpy as np

    rng = np.random.default_rng(42)
    frames = []
    for c in range(n_cells):
        base = 3.2 + 0.2 * rng.random()
        slope1 = -0.0015 - 0.0005 * rng.random()
        slope2 = slope1 * (2.5 + rng.random())
        knee_at = rng.integers(150, 300)
        cycles = np.arange(n_cycles)
        caps = base + slope1 * cycles
        caps[knee_at:] = caps[knee_at - 1] + slope2 * (cycles[knee_at:] - cycles[knee_at - 1])
        noise = rng.normal(0, 0.01, size=n_cycles)
        caps = caps + noise
        df = pd.DataFrame(
            {
                "dataset": "demo",
                "cell_id": f"C{c+1}",
                "cycle_index": cycles,
                "capacity_ah": caps,
            }
        )
        frames.append(df)
    return pd.concat(frames, ignore_index=True)


def main():
    ap = argparse.ArgumentParser(description="Battery Knee Lab CLI")
    ap.add_argument("--dataset", default="generic_csv", help="Dataset loader key defined in the datasets config")
    ap.add_argument("--path", default="", help="Path to CSV/Parquet (for generic) or folder/cloud prefix for dataset loader")
    ap.add_argument("--out", default="outputs", help="Output folder")
    ap.add_argument("--demo", action="store_true", help="Run with synthetic demo data")
    ap.add_argument("--config", default=None, help="Path to datasets.yaml; defaults to configs/datasets.yaml")
    ap.add_argument("--limit", type=int, default=None, help="Optional row limit for quick experiments")
    ap.add_argument("--dataset-label", default=None, help="Override dataset column when using generic_csv")
    ap.add_argument("--list-datasets", action="store_true", help="List available dataset keys and exit")
    ap.add_argument("--log-level", default=None, help="Logging level (DEBUG, INFO, WARNING, ...)")
    args = ap.parse_args()

    configure_logging(args.log_level)
    logger = logging.getLogger(__name__)

    if args.list_datasets:
        print(explain_available_datasets(args.config))
        sys.exit(0)

    log_event(logger, "cli.start", dataset=args.dataset, demo=args.demo)
    df = _load(args)
    if len(df) == 0:
        print("No data loaded. Check your --path and --dataset.")
        sys.exit(0)

    df = cleaning.clean_pipeline(df)
    df = features.add_rates(df)

    summaries = []
    groups = df.groupby(["dataset", "cell_id"])
    df_out = []
    for (ds, cid), g in groups:
        res = knee.detect_knees_for_group(g)
        g = g.copy()
        for key in [
            "knee_cycle_pw",
            "knee_cycle_kn",
            "knee_cycle_rp",
            "knee_cycle_drop",
            "knee_cycle_consensus",
            "knee_confidence",
        ]:
            g[key] = res.get(key)
        df_out.append(g)
        summaries.append({"dataset": ds, "cell_id": cid, **{k: v for k, v in res.items() if not k.endswith("_info")}})

    df_all = pd.concat(df_out, ignore_index=True)
    os.makedirs(args.out, exist_ok=True)
    df_all.to_csv(os.path.join(args.out, "processed_with_features.csv"), index=False)
    pd.DataFrame(summaries).to_csv(os.path.join(args.out, "knee_summary.csv"), index=False)

    kpis = features.compute_group_kpis(df_all)
    kpis.to_csv(os.path.join(args.out, "kpi_summary.csv"), index=False)

    if not kpis.empty:
        fleet = (
            kpis.groupby("dataset")
            .agg(
                cycles_p95=("cycles_recorded", lambda s: float(s.quantile(0.95))),
                median_knee_cycle=("knee_cycle_consensus", "median"),
                capacity_retention_median=("capacity_retention_pct", "median"),
                knee_confidence_median=("knee_confidence", "median"),
            )
            .reset_index()
        )
        fleet.to_csv(os.path.join(args.out, "fleet_summary.csv"), index=False)

    figdir = os.path.join(args.out, "figures")
    dashdir = os.path.join(args.out, "dashboards")
    for (ds, cid), g in df_all.groupby(["dataset", "cell_id"]):
        visualize.plot_capacity_curve(g, figdir)
        visualize.export_capacity_dashboard(g, dashdir)

    log_event(logger, "cli.complete", output_dir=args.out, rows=int(len(df_all)))
    print(f"Done. CSVs saved to {args.out}. Figures in {figdir}. Dashboards in {dashdir}.")


if __name__ == "__main__":
    main()
