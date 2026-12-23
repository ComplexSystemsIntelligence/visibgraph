> Horizontal visibility graph grown one observation at a time. The stack of the O(N) construction is kept between updates: a new observation pops the lower observations it can see and links to the first one at least as high.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.construct.OnlineHVG.html

# visibgraph.construct.OnlineHVG

classvisibgraph.construct.OnlineHVG(*max_history=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/windows.html#OnlineHVG)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Horizontal visibility graph grown one observation at a time.

The stack of the $O(N)$ construction is kept between updates: a new observation pops the lower observations it can see and links to the first one at least as high. Each update returns the new edges; the amortized cost per observation is constant.

Parameters:

**max_history**[`int`](https://docs.python.org/3/builtins/functions.html#int), `optional`

Forget edges older than this many observations (bounded memory); the stack itself is always exact.

Examples

```
>>> from visibgraph.construct import OnlineHVG
>>> h = OnlineHVG()
>>> for v in [3, 1, 2, 4]:
...     _ = h.append(v)
>>> h.graph().edges.tolist()
[[0, 1], [0, 2], [0, 3], [1, 2], [2, 3]]

```

append(*value*, *time=None*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/windows.html#OnlineHVG.append)

Add an observation; return the edges `(i,j)` it creates (`j` is the new node).

degree()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/windows.html#OnlineHVG.degree)

Current degrees of all nodes.

extend(*values*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/windows.html#OnlineHVG.extend)

Append several observations; return all new edges.

graph()[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/construct/windows.html#OnlineHVG.graph)

The current graph as a `VisibilityGraph`.
