# Tuning

- Model: random forest with 300 trees.
- Options tested: min_samples_leaf = 2, 5, 20 and max_features = sqrt, 0.3.
- Budget: 6 versions, 5-fold cross-validation, training data only.
- Metric: recall when calling the top 20% of clients.

| min_samples_leaf | max_features | recall |
|---|---|---|
| 2 | sqrt | 0.608 |
| 2 | 0.3 | 0.609 |
| 5 | sqrt | 0.616 |
| 5 | 0.3 | 0.613 |
| 20 | sqrt | 0.606 |
| 20 | 0.3 | 0.609 |

- Chosen: min_samples_leaf = 5, max_features = sqrt.
- What I conclude: The difference between the versions is not very big, but it is not small either, because 1% matters a lot for a bank.