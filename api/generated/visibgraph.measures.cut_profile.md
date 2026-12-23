> Number of lines of sight that cross each gap between consecutive observations. Entry c_t, t=0..N-2, counts the edges (i,j) with i≤ t<j. A dominant peak blocks the view across it, so the profile dips at visibility barriers;

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.measures.cut_profile.html

# visibgraph.measures.cut_profile

visibgraph.measures.cut_profile(*G*, *normalized=False*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/measures.html#cut_profile)

Number of lines of sight that cross each gap between consecutive observations.

Entry $c_t$, $t=0..N-2$, counts the edges $(i,j)$ with $i\le t<j$. A dominant peak blocks the view across it, so the profile dips at *visibility barriers*; in the bottom graph it dips at deep troughs. With `normalized=True` the counts are divided by the number of node pairs across the gap, $(t+1)(N-t-1)$.
