""" 
A number is selected at random from 1 through 100, inclusive.  What is the probability that the number is a divisor of 50? Express your answer as a common fraction.

There are 100 numbers possible between 1 and 100. There are 6 divisors of 50: 1,2,5,10,25,50.  So the probability that a randomly selected number is a divisor of 50 is $\\dfrac{6}{100} = \\boxed{\\dfrac{3}{50}}$.
"""

import random
from fractions import Fraction
class Question():
    def initialization(self):
        self.a = random.randint(1, 100)
        self.b = random.randint(self.a, 1000)

    def solution(self):
        perfect_squares = [i ** 2 for i in range(1, int(self.b ** 0.5) + 1)]
        count = len([x for x in perfect_squares if self.a <= x <= self.b])
        total_numbers = self.b - self.a + 1
        probability = Fraction(count, total_numbers).limit_denominator()
        # probability = count / total_numbers
        return "\\frac{%d}{%d}" % (probability.numerator, probability.denominator)

    def generation(self):
        question = f"A number is selected at random from {self.a} through {self.b}, inclusive.  What is the probability that the number is a perfect square?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())