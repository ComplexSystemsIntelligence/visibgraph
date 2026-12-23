> Start and stop indices of windows of width observations, moved by step.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.sliding_windows.html

# visibgraph.construct.sliding_windows

visibgraph.construct.sliding_windows(*n*, *width*, *step=1*, ***, *drop_last=True*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/windows.html#sliding_windows)

Start and stop indices of windows of `width` observations, moved by `step`.

```
>>> sliding_windows(10, 4, 3)
[(0, 4), (3, 7), (6, 10)]

```
