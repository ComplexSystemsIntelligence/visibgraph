> Sequential visibility-graph motif profile. Every run of size consecutive nodes induces a subgraph that always contains the path of consecutive nodes; the motif is the set of the other edges present.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.motif_profile.html

# visibgraph.measures.motif_profile

visibgraph.measures.motif_profile(*G*, *size=4*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/measures.html#motif_profile)

Sequential visibility-graph motif profile.

Every run of `size` consecutive nodes induces a subgraph that always contains the path of consecutive nodes; the *motif* is the set of the other edges present. The profile is the relative frequency of every motif along the series (Iacovacci and Lacasa, 2016). Sizes 3–5 are practical.

Returns:

[`pandas.Series`](https://pandas.pydata.org/docs/reference/api/pandas.Series.html#pandas.Series)

Index: motif names ([`motif_names()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.motif_names.html#visibgraph.measures.motif_names)), values: frequencies.
