""" 
Ben flips a fair nickel four times. What is the probability that Ben flips Head, Tail, Head, Tail, in that order? Express your answer as a common fraction.

Since any given flip has equal probability of $\\frac{1}{2}$ of being a Head or a Tail, and all outcomes are equally likely, the precise sequence given is equal to $\\frac{1}{2^4} = \\boxed{\\frac{1}{16}}$.
"""


# Q498.py
from fractions import Fraction
import random

# S4.
class Question:
    def initialization(self):
        self.flips = random.randint(1, 10)  
        self.sequence = [random.choice(["Head", "Tail"]) for _ in range(self.flips)]  

    def solution(self):
        probability = (1/2) ** self.flips
        answer = Fraction(probability).limit_denominator()
        return "\\frac{%d}{%d}" % (answer.numerator, answer.denominator)

    def generation(self):
        answer = self.solution()
        question = f"Ben flips a fair nickel {self.flips} times. What is the probability that Ben flips {self.sequence}, in that order? Express your answer as a common fraction."
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())