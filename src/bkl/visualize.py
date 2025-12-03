from __future__ import annotations

import os
from typing import Optional

import matplotlib.pyplot as plt
import pandas as pd

try:  # pragma: no cover - optional dependency
    import plotly.graph_objects as go
    from plotly.subplots import make_subplots
except ImportError:  # pragma: no cover - optional dependency
    go = None
    make_subplots = None


def plot_capacity_curve(g: pd.DataFrame, outdir: str, title_prefix: str = "") -> str:
    cell = f"{g['dataset'].iloc[0]} | {g['cell_id'].iloc[0]}"
    plt.figure()
    plt.plot(g["cycle_index"], g["capacity_ah"], label="capacity_raw", alpha=0.5)
    plt.plot(g["cycle_index"], g.get("capacity_smooth", g["capacity_ah"]), label="capacity_smooth")
    for col, label in [
        ("knee_cycle_pw", "PW knee"),
        ("knee_cycle_kn", "Kneedle knee"),
        ("knee_cycle_rp", "Ruptures knee"),
        ("knee_cycle_consensus", "Consensus knee"),
    ]:
        if col in g.columns and g[col].notna().any():
            kc = g[col].dropna().iloc[0]
            if pd.notna(kc):
                plt.axvline(kc, linestyle="--", label=f"{label}: {int(kc)}")
    plt.xlabel("Cycle")
    plt.ylabel("Capacity (Ah)")
    plt.title(f"{title_prefix} {cell}".strip())
    plt.legend()
    os.makedirs(outdir, exist_ok=True)
    fname = os.path.join(outdir, f"{g['dataset'].iloc[0]}_{g['cell_id'].iloc[0]}_capacity.png".replace(" ", "_"))
    plt.savefig(fname, dpi=200, bbox_inches="tight")
    plt.close()
    return fname


def build_capacity_dashboard(g: pd.DataFrame, title_prefix: str = ""):
    if go is None or make_subplots is None:
        raise ImportError("plotly is required for interactive dashboards")

    cell = f"{g['dataset'].iloc[0]} | {g['cell_id'].iloc[0]}"
    title = f"{title_prefix} {cell}".strip()

    fig = make_subplots(rows=2, cols=1, shared_xaxes=True, vertical_spacing=0.12, row_heights=[0.7, 0.3])

    fig.add_trace(
        go.Scatter(x=g["cycle_index"], y=g["capacity_ah"], mode="lines", name="Capacity raw", opacity=0.4),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Scatter(x=g["cycle_index"], y=g.get("capacity_smooth", g["capacity_ah"]), mode="lines", name="Capacity smooth"),
        row=1,
        col=1,
    )

    for col, label in [
        ("knee_cycle_pw", "PW"),
        ("knee_cycle_kn", "Kneedle"),
        ("knee_cycle_rp", "Ruptures"),
        ("knee_cycle_consensus", "Consensus"),
    ]:
        if col in g.columns and g[col].notna().any():
            kc = g[col].dropna().iloc[0]
            fig.add_trace(
                go.Scatter(
                    x=[kc, kc],
                    y=[g["capacity_smooth"].min(), g["capacity_smooth"].max()],
                    mode="lines",
                    name=f"Knee {label}: {int(kc)}",
                    line=dict(dash="dash"),
                ),
                row=1,
                col=1,
            )

    if "deg_rate_roll" in g.columns:
        fig.add_trace(
            go.Scatter(x=g["cycle_index"], y=g["deg_rate_roll"], mode="lines", name="Deg rate roll"),
            row=2,
            col=1,
        )
    if "resistance_delta_mohm" in g.columns:
        fig.add_trace(
            go.Scatter(x=g["cycle_index"], y=g["resistance_delta_mohm"], mode="lines", name="Resistance Δ (mΩ)"),
            row=2,
            col=1,
        )

    fig.update_xaxes(title_text="Cycle", row=2, col=1)
    fig.update_yaxes(title_text="Capacity (Ah)", row=1, col=1)
    fig.update_yaxes(title_text="Derived metrics", row=2, col=1)
    fig.update_layout(title=title, legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))

    return fig


def export_capacity_dashboard(g: pd.DataFrame, outdir: str, title_prefix: str = "") -> Optional[str]:
    if go is None:
        return None
    fig = build_capacity_dashboard(g, title_prefix=title_prefix)
    os.makedirs(outdir, exist_ok=True)
    fname = os.path.join(outdir, f"{g['dataset'].iloc[0]}_{g['cell_id'].iloc[0]}_capacity.html".replace(" ", "_"))

    # Build a lightweight page with a collapsible “how to use” section ahead of the chart.
    fig_html = fig.to_html(full_html=False, include_plotlyjs="cdn")
    instructions = """
<details style="margin: 12px 0;">
  <summary style="font-size:16px;cursor:pointer;">How to read this dashboard</summary>
  <ol style="margin-top:8px;">
    <li>Hover on the lines to see exact cycle and capacity values.</li>
    <li>Use the legend to toggle lines on/off (e.g., hide raw or show only smoothed).</li>
    <li>Knee markers (dashed lines) show where the battery starts degrading faster.</li>
    <li>Scroll/zoom with your mouse or pinch to focus on a specific cycle range.</li>
    <li>Lower panel (if present) shows extra metrics like rolling degradation rate.</li>
  </ol>
</details>
"""
    page = f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8" />
  <title>Battery capacity dashboard</title>
</head>
<body style="font-family:Arial, sans-serif; max-width: 1200px; margin: auto; padding: 16px;">
  <h2 style="margin:0 0 12px 0;">Battery capacity dashboard</h2>
  {instructions}
  {fig_html}
</body>
</html>
"""
    with open(fname, "w", encoding="utf-8") as fh:
        fh.write(page)
    return fname


__all__ = ["plot_capacity_curve", "build_capacity_dashboard", "export_capacity_dashboard"]
