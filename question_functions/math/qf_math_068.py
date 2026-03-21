""" 
What is the least common multiple of 72 and 96?

Prime factorize 72 as $2^3\\cdot 3^2$ and 96 as $2^5\\cdot 3$.  The exponent of 2 in any common multiple of 72 and 96 must be at least 5, and the exponent of 3 must be at least 2.  Therefore, the least common multiple of 72 and 96 is $2^5\\cdot 3^2=\\boxed{288}$.
"""

import random
import math

class Question():
    def initialization(self):
        self.a = random.randint(1, 100)
        self.b = random.randint(1, 100)

    def solution(self):
        gcd = math.gcd(self.a, self.b)
        lcm = abs(self.a * self.b) // gcd
        return lcm

    def generation(self):
        question = f"What is the least common multiple of {self.a} and {self.b}?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())