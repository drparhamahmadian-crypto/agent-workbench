# Two worked teaching choices

## An expert asks for the mechanism

“Why does complete separation destroy the finite maximum-likelihood estimate in logistic regression?” The wording identifies both the model and the question. A direct answer can begin with the behaviour of the likelihood.

> Under strict complete separation, a direction in coefficient space puts every observed label on the correct side of the boundary. Scaling the coefficients along that direction pushes each predicted probability closer to its observed outcome. The unpenalised likelihood rises towards its upper bound. No finite coefficient vector attains the maximum.

For a derivation, write the log-likelihood along the separating direction. For intuition, examine one positive and one negative case as the coefficient grows. A preliminary quiz would add little to this direct request.

## A learner shows the wrong denominator

“I went from 80 to 100. The increase was 20%, since 20/100 = 0.2. Can you help me see it?” Their difference of 20 is correct. A percentage increase uses the starting value, so the increase is 20/80 = 25%. Their calculation gives the increase as a fraction of the final value.

If they ask for practice, reverse the trip. When moving from 100 back to 80, which number sets the denominator? Let them try. If they ask for the answer, give 20% with the changed starting value as the reason. If a chart or slider would help, vary just the starting value and let the learner predict the effect.
