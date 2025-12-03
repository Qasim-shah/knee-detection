from __future__ import annotations

from typing import Dict, Optional, Tuple

import numpy as np
import pandas as pd

try:  # pragma: no cover - optional dependency
    import ruptures as rpt
except ImportError:  # pragma: no cover - optional dependency
    rpt = None


def piecewise_knee(cycles: np.ndarray, caps: np.ndarray, min_seg: int = 10) -> Tuple[Optional[int], Dict[str, object]]:
    """Simple 1-break (2-segment) least-squares fit."""
    # Count how many points we have.
    n = len(cycles)
    # Start with no knee picked yet.
    best = {"rss": np.inf, "idx": None, "params": None}
    # Slide the break point across the curve.
    for k in range(min_seg, n - min_seg):
        # Split the x and y values into before and after the break.
        x1, y1 = cycles[:k], caps[:k]
        x2, y2 = cycles[k:], caps[k:]
        # Build the straight-line pieces for the first half.
        A1 = np.vstack([x1, np.ones(len(x1))]).T
        a1, b1 = np.linalg.lstsq(A1, y1, rcond=None)[0]
        # Build the straight-line pieces for the second half.
        A2 = np.vstack([x2, np.ones(len(x2))]).T
        a2, b2 = np.linalg.lstsq(A2, y2, rcond=None)[0]
        # Measure how far the two-line fit is from the real points.
        rss = ((y1 - (a1 * x1 + b1)) ** 2).sum() + ((y2 - (a2 * x2 + b2)) ** 2).sum()
        # Keep the break that makes the fit closest.
        if rss < best["rss"]:
            best = {"rss": rss, "idx": k, "params": {"a1": a1, "b1": b1, "a2": a2, "b2": b2}}
    # Return the best knee spot we found.
    return best["idx"], best


def kneedle_knee(cycles: np.ndarray, caps: np.ndarray, sensitivity: float = 1.0) -> Tuple[Optional[int], Dict[str, object]]:
    """Kneedle-style knee detection on capacity-vs-cycle after normalization."""
    # Stretch cycles so they run from 0 to 1.
    x = (cycles - cycles.min()) / (cycles.max() - cycles.min() + 1e-9)
    # Stretch capacities so they run from 0 to 1.
    y = (caps - caps.min()) / (caps.max() - caps.min() + 1e-9)
    # Flip the y-axis so a drop becomes a bump we can spot.
    y = 1.0 - y
    # Look at the gap between the curve and the straight line y=x.
    d = y - x
    # Smooth the gap a little to calm noise.
    w = 7
    ds = pd.Series(d).rolling(w, min_periods=1).mean().to_numpy()
    # Set a cutoff for what counts as a big bump.
    thr = ds.mean() + sensitivity * ds.std()
    # Find peaks that rise above their neighbors and the cutoff.
    idxs = np.where((ds[1:-1] > ds[:-2]) & (ds[1:-1] > ds[2:]) & (ds[1:-1] > thr))[0] + 1
    # If no peaks, we have no knee guess.
    if len(idxs) == 0:
        return None, {"threshold": thr}
    # Otherwise pick the first peak as the knee.
    return int(idxs[0]), {"threshold": thr}


def ruptures_knee(cycles: np.ndarray, caps: np.ndarray, penalty: float = 5.0) -> Tuple[Optional[int], Dict[str, object]]:
    """Change-point detection using ruptures binary segmentation."""
    # If the optional library is missing, skip this method.
    if rpt is None:
        return None, {"available": False}
    # Shape the data for the library.
    signal = caps.reshape(-1, 1)
    # Ask ruptures to search for one big change.
    algo = rpt.Binseg(model="linear").fit(signal)
    bkps = algo.predict(n_bkps=1)
    # If none found, there is no knee from this method.
    if not bkps:
        return None, {"bkps": []}
    # Convert break position into our index space.
    idx = bkps[0] - 1
    # Guard against breaks that land outside the data.
    if idx <= 0 or idx >= len(cycles):
        return None, {"bkps": bkps}
    # Return the knee index and the details.
    return int(idx), {"bkps": bkps, "penalty": penalty}


def _largest_drop_knee(cycles: np.ndarray, caps: np.ndarray) -> Tuple[Optional[int], Dict[str, object]]:
    """Find the biggest single-step drop as a simple fallback."""
    # If we do not have enough points, skip.
    if len(caps) < 3:
        return None, {"reason": "too_short"}
    # Measure how much capacity changes from one point to the next.
    diffs = np.diff(caps)
    # Find where the drop is the most negative.
    worst_idx = int(np.argmin(diffs))
    biggest_drop = float(diffs[worst_idx])
    # If the worst change is actually a rise, there is no knee.
    if biggest_drop >= 0:
        return None, {"reason": "no_drop", "drop": biggest_drop}
    # Only accept if the drop is at least 1% of the starting value.
    start = caps[0] if caps[0] != 0 else 1.0
    if abs(biggest_drop) < 0.01 * abs(start):
        return None, {"reason": "drop_too_small", "drop": biggest_drop}
    # Convert the diff index to the original array index.
    return worst_idx + 1, {"drop": biggest_drop}


def _consensus_cycle(candidates: Dict[str, Optional[int]], tolerance: int = 5) -> Tuple[Optional[int], float]:
    # Collect only the knee guesses that are real numbers.
    values = [v for v in candidates.values() if v is not None]
    # If nobody made a guess, we cannot vote.
    if not values:
        return None, 0.0
    # Use the middle value so one wild guess does not win.
    median = int(np.median(values))
    # Count how many guesses land close to the middle.
    votes = sum(1 for v in values if abs(v - median) <= tolerance)
    # Confidence is the share of methods that agree.
    confidence = votes / len(candidates)
    return median, confidence


def _pick_capacity_column(g: pd.DataFrame) -> str:
    # Prefer the smoothed capacity if it exists and has numbers.
    if "capacity_smooth" in g.columns and g["capacity_smooth"].notna().any():
        return "capacity_smooth"
    # Otherwise fall back to the raw capacity.
    return "capacity_ah"


def detect_knees_for_group(g: pd.DataFrame) -> Dict[str, object]:
    # Sort the data so cycles are in order.
    g = g.sort_values("cycle_index")
    # Choose which capacity column to use.
    cap_col = _pick_capacity_column(g)
    # Drop rows that are missing cycle or capacity info.
    g = g.dropna(subset=["cycle_index", cap_col])
    # Turn the columns into numpy arrays for math.
    cycles = g["cycle_index"].to_numpy().astype(float)
    caps = g[cap_col].to_numpy().astype(float)
    # If there is nothing left, report no knee.
    if len(g) == 0:
        return {
            "knee_cycle_pw": None,
            "knee_cycle_kn": None,
            "knee_cycle_rp": None,
            "knee_cycle_consensus": None,
            "knee_confidence": 0.0,
        }

    # Always try the simple drop finder so short files still get a guess.
    idx_drop, info_drop = _largest_drop_knee(cycles, caps)

    # Run the other methods only when enough points exist.
    idx_pw, info_pw = (None, {"skipped": True})
    idx_kn, info_kn = (None, {"skipped": True})
    idx_rp, info_rp = (None, {"skipped": True})

    if len(g) >= 8:
        idx_pw, info_pw = piecewise_knee(cycles, caps, min_seg=max(3, len(g) // 8))
    if len(g) >= 6:
        idx_kn, info_kn = kneedle_knee(cycles, caps, sensitivity=0.8)
    if len(g) >= 12:
        idx_rp, info_rp = ruptures_knee(cycles, caps)

    # Convert index positions back into cycle numbers.
    knee_cycle_pw = int(cycles[idx_pw]) if idx_pw is not None else None
    knee_cycle_kn = int(cycles[idx_kn]) if idx_kn is not None else None
    knee_cycle_rp = int(cycles[idx_rp]) if idx_rp is not None else None
    knee_cycle_drop = int(cycles[idx_drop]) if idx_drop is not None else None

    # Let all methods vote on the best knee spot.
    consensus, confidence = _consensus_cycle(
        {"piecewise": knee_cycle_pw, "kneedle": knee_cycle_kn, "ruptures": knee_cycle_rp, "largest_drop": knee_cycle_drop}
    )

    # Return the knee guesses and extra info for debugging.
    return {
        "knee_cycle_pw": knee_cycle_pw,
        "knee_cycle_kn": knee_cycle_kn,
        "knee_cycle_rp": knee_cycle_rp,
        "knee_cycle_drop": knee_cycle_drop,
        "knee_cycle_consensus": consensus,
        "knee_confidence": confidence,
        "pw_info": info_pw,
        "kn_info": info_kn,
        "rp_info": info_rp,
        "drop_info": info_drop,
    }


__all__ = [
    "piecewise_knee",
    "kneedle_knee",
    "ruptures_knee",
    "detect_knees_for_group",
]
