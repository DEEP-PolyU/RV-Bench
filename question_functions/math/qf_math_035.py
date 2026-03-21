""" 
Evaluate $\\left\\lceil\\sqrt{27}\\right\\rceil - \\left\\lfloor\\sqrt{26}\\right\\rfloor$.

Because $\\sqrt{25}<\\sqrt{26}<\\sqrt{27}<\\sqrt{36}$, we have $\\left\\lceil\\sqrt{27}\\right\\rceil=6$ and $\\left\\lfloor\\sqrt{26}\\right\\rfloor=5$.  The expression thus evaluates to $6-5=\\boxed{1}$.
"""


# Q441.py
import math
import random
from fractions import Fraction

# S3.
class Question:
    def initialization(self):
        self.a = random.randint(40, 60)
        self.b = random.randint(1, 30)

    def solution(self):
        result = math.ceil(math.sqrt(self.a)) - math.floor(math.sqrt(self.b))
        return result

    def generation(self):
        result = self.solution()
        question = "Evaluate $\\left\\lceil\\sqrt{%d}\\right\\rceil - \\left\\lfloor\\sqrt{%d}\\right\\rfloor$." % (self.a, self.b)
        answer = f"{result}"
        return {"Question": question, "Answer": answer}

object = Question()
object.initialization()
print(object.generation())