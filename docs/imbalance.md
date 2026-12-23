# Class imbalance

- Problem: only about 12% of the clients say yes.
- Method: I do not use the usual 0.5 threshold. I rank the clients by score and call the top 20%.
- Why: The bank can only call some clients, so the order is more important than the exact score.
- Not used: class weights and resampling, to keep the model simple.