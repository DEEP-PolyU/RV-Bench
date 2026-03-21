""" 
Suppose we have 2 fair 6-sided dice numbered from 1 to 6.  If we roll them both, what is the probability that the two numbers shown sum to 7?

There are 6 equally likely outcomes for each die, so there are $6 \\times 6 = 36$ total equally likely outcomes for both dice together. The outcomes which sum to 7 are: 1 + 6, 2 + 5, 3 + 4, 4 + 3, 5 + 2, and 6 + 1, for a total of 6 equally likely successful outcomes.  Therefore, the probability of rolling a sum of 7 is $\\frac{6}{36} = \\boxed{\\frac{1}{6}}$.
"""

import random
from fractions import Fraction

# S2
class Question:

    def initialization(self):
        self.num_dice = random.randint(2, 5)
        self.target_sum = random.randint(self.num_dice, 6 * self.num_dice)

    def solution(self):
        outcomes = 0
        total_outcomes = 6 ** self.num_dice
        for outcome in range(1, total_outcomes + 1):
            dice_values = [(outcome // (6 ** i)) % 6 + 1 for i in range(self.num_dice)]
            if sum(dice_values) == self.target_sum:
                outcomes += 1
        probability = outcomes / total_outcomes
        answer = Fraction(probability).limit_denominator()
        return "\\frac{%d}{%d}" % (answer.numerator, answer.denominator)

    def generation(self):
        question = f"{self.num_dice} fair 6-sided dice are rolled. What is the probability that the numbers shown sum to {self.target_sum}? Express the answer in fraction form."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())
