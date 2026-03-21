# Q694.py
"""
Question
"How many positive integers less than 103 have an odd number of positive divisors?"
Solution
"The only positive integers that have an odd number of positive divisors are perfect squares, so the only positive integers less than 103 that have an odd number of positive divisors are $1, 4, 9, \\ldots, 100$.  There are $\\boxed{10}$ of these numbers."
"""
from random import *

# S2.
class Question:
   
    def initialization(self):
        self.coef1 = randint(100, 10000)

    def solution(self):
        return int(self.coef1**0.5)

    def generation(self):
        question = f"How many positive integers less than {self.coef1} have an odd number of positive divisors?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())
