import numpy as np
import pandas as pd

from bkl import knee


def test_knee_detection_consensus():
    cycles = np.arange(0, 200)
    caps = np.where(cycles < 100, 3.2 - 0.001 * cycles, 3.2 - 0.001 * 100 - 0.005 * (cycles - 100))
    df = pd.DataFrame({"cycle_index": cycles, "capacity_smooth": caps})
    res = knee.detect_knees_for_group(df.assign(dataset="demo", cell_id="A1"))
    assert res["knee_cycle_consensus"] is not None
    assert res["knee_confidence"] >= 0
