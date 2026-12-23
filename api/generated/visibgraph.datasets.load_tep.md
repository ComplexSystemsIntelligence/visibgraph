> Tennessee Eastman process data (Downs and Vogel, 1993; Braatz data sets). 0 (normal) or one of the faults in TEP_FAULTS. "train" is available for normal operation only (500 samples);

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.load_tep.html

# visibgraph.datasets.load_tep

visibgraph.datasets.load_tep(*fault=0*, *split='test'*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/datasets/_bundled.html#load_tep)

Tennessee Eastman process data (Downs and Vogel, 1993; Braatz data sets).

Parameters:

**fault**[`int`](https://docs.python.org/3/builtins/functions.html#int)

0 (normal) or one of the faults in [`TEP_FAULTS`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.TEP_FAULTS.html#visibgraph.datasets.TEP_FAULTS).

**split**{“test”, “train”}

`"train"` is available for normal operation only (500 samples); a test set has 960 samples, the fault starting after sample 160.

Returns:

[`pandas.DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)

52 columns `XMEAS1`–`XMEAS41` and `XMV1`–`XMV11`; the attribute `df.attrs["fault_start"]` gives the first faulty sample.

## Examples using `visibgraph.datasets.load_tep`

!

[Monitoring the Tennessee Eastman process](https://complexsystemsintelligence.github.io/visibgraph/auto_examples/07_applications/plot_02_tennessee_eastman.html)

Monitoring the Tennessee Eastman process
