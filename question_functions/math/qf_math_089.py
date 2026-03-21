"""
Suppose that we roll two fair 6-sided dice.  What is the probability that the two numbers rolled sum to 4?

There are 3 ways to roll a sum of 4: 3 on the first die and 1 on the second die, 2 on the first die and 2 on the second die, and 1 on the first die and 3 on the second die.  There are 36 total possibilities, so the probability is $\\dfrac{3}{36} = \\boxed{\\dfrac{1}{12}}$.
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
        question = f"Suppose that we roll {self.num_dice} fair 6-sided dice. What is the probability that the  {self.num_dice} numbers rolled sum to {self.target_sum}?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())