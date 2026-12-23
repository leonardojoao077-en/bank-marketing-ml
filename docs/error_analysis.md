# Error analysis

I looked at 20 of the worst errors (cross-validation, training data only).

## Group 1: Had the capacity, but the model did not see it
- Clients who wanted the deposit, but got a very low score (10 clients).
- What they have in common: 10 of 10 have an unknown previous campaign, 9 have an unknown contact type, 8 have a housing loan and 8 were called in May.
- My idea: A client with a housing loan can still want to save money, for future expenses or for a good purpose.

## Group 2: Accepted before, refused now
- Clients who got a very high score, but said no (10 clients).
- What they have in common: 10 of 10 said yes in the previous campaign, and none has a housing loan.
- My idea: A client who accepted before can refuse now. It depends on the offer. If the new offer is bad, the client says no.