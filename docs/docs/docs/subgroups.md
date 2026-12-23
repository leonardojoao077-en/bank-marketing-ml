# Subgroup performance

Metric: recall when calling the top 20% (cross-validation, training data only).

| Group | Recall | Interested clients |
|---|---|---|
| Age up to 30 | 0.726 | 934 |
| Age 31 to 60 | 0.526 | 2889 |
| Age over 60 | 1.000 | 408 |
| No housing loan | 0.769 | 2675 |
| Housing loan | 0.353 | 1556 |

- Share of clients called: 34.0% (up to 30), 14.7% (31 to 60), 98.7% (over 60).
- My conclusion: The model is worse for clients from 31 to 60 years old and for clients with a housing loan. The 100% for clients over 60 does not mean the model is perfect, because it calls almost all of them.