""" 
A suitcase lock has 4 dials with the digits $0, 1, 2,..., 9$ on each. How many different settings are possible if all four digits have to be different?

There are 10 possibilities for the first digit. After the first digit has been chosen, there are 9 possibilities for the second digit.  After these two digits have been chosen, there are 8 possibilities for the third digit and after the first three digits have been chosen there are 7 possibilities for the last digit. The total number of possible settings is $10\\cdot 9\\cdot 8\\cdot7=\\boxed{5040}$.
"""
import math
import random

class Question():
    def initialization(self):
        self.n = random.randint(1, 10)
    def solution(self):
        if self.n > 10:
            return 0 
        total_settings = math.perm(10, self.n)
        return total_settings

    def generation(self):
        question = f"A suitcase lock has {self.n} dials with the digits $0, 1, 2,..., 9$ on each. How many different settings are possible if all {self.n} digits have to be different?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())