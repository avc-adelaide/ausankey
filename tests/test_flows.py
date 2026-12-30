import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest
from matplotlib.collections import PolyCollection

import ausankey as sky

# a, b and c change label between stages (colour-blended flows); "d" stops after stage 2
MIXED = pd.DataFrame(
    {
        "L1": ["a", "a", "b", "c", "c"],
        "W1": [3, 1, 2, 2, 1],
        "L2": ["a", "b", "b", "a", "d"],
        "W2": [2.5, 1.5, 2, 2, 1.5],
        "L3": ["x", "b", "y", "a", None],
        "W3": [3, 1, 2.5, 1, np.nan],
    }
)


@pytest.mark.parametrize("flow_edge", [False, True])
def test_mixed_flows(flow_edge):
    fig, ax = plt.subplots()
    sky.sankey(ax=ax, data=MIXED, flow_edge=flow_edge)
    fig.canvas.draw()
    plt.close(fig)


def test_flows_drawn_as_few_shapes():
    # one shape per node and per flow (4 + 2), not one per slice of each flow
    fig, ax = plt.subplots()
    data = pd.DataFrame({"L1": ["a", "b"], "W1": [1, 2], "L2": ["a", "b"], "W2": [2, 1]})
    sky.sankey(ax=ax, data=data)
    flows = [c for c in ax.collections if isinstance(c, PolyCollection)]
    assert len(flows) == 6
    plt.close(fig)
