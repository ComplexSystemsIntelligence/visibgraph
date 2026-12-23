> Agreement of predicted and true change points. Returns precision, recall and F1 with a tolerance of margin points (each true change point matched at most once), the covering of the true segmentation by the predicted one (van den…

Source: https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.segmentation_scores.html

# visibgraph.segment.segmentation_scores

visibgraph.segment.segmentation_scores(*true*, *pred*, *n*, *margin=5*)[[source]](https://complexsystemsintelligence.github.io/visibgraph/_modules/visibgraph/segment.html#segmentation_scores)

Agreement of predicted and true change points.

Returns precision, recall and F1 with a tolerance of `margin` points (each true change point matched at most once), the *covering* of the true segmentation by the predicted one (van den Burg and Williams, 2020), the adjusted Rand index of the segment labels and the Hausdorff distance of the change-point sets.
