# Data quality log

## poutcome
- Problem: 36,959 clients have "unknown".
- Decision: keep them.
- Why: I kept these clients because almost all of them were never contacted before, so there is no previous result.

## education
- Problem: 1,857 clients have "unknown".
- Decision: keep them.
- Why: I kept these clients because they are few and the rest of their information is still useful.
## balance
- Problem: some values are negative (minimum -8,019).
- Decision: keep them.
- Why: A negative balance is possible. It means the client owes money to the bank.
## campaign
- Problem: one client was called 63 times. The average is 3.
- Decision: keep them.
- Why: It is rare, but it is possible for a bank to call a client many times.
## duration (data leakage)
- Problem: the call duration is only known after the call.
- Decision: remove this column from the model.
- Why: The bank must decide who to call before calling. Using duration would be cheating.
## campaign (data leakage)
- Problem: the final number of calls is only known after the campaign.
- Decision: remove this column from the model. Keep all the clients.
- Why: The bank does not know this number before the first call.
## contact (unknown values)
- Problem: 13,020 clients have an unknown contact type.
- Decision: keep the clients and use "unknown" as its own group.
- Why: They are too many to remove (about 29% of the data).

## job (unknown values)
- Problem: 288 clients have an unknown job.
- Decision: keep the clients and use "unknown" as its own group.
- Why: They are few (less than 1%), and the other information about them is still useful.