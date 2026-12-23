# What the model uses

- Method: permutation importance (shuffle one column and see how much recall drops).
- Top 3: month (0.130), contact (0.094), housing (0.025).
- Almost no effect: job, balance, default, education, marital.
- My conclusion: The model depends a lot on the month. If the months change in the future, the model can make mistakes, because it learned an old rule.
# What the model uses

- Method: permutation importance (shuffle one column and see how much recall drops).
- Top 3: month (0.130), contact (0.094), housing (0.025).
- Almost no effect: job, balance, default, education, marital.
- My conclusion: The model depends a lot on the month. If the months change in the future, the model can make mistakes, because it learned an old rule.