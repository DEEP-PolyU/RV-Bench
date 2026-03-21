""" 
Simplify the fraction $\\frac{16}{20}$.

Since 16 and 20 have a common factor of 4, we can simplify \\[\n\\frac{16}{20}=\\frac{4\\cdot 4}{5\\cdot 4}=\\frac{4\\cdot \\cancel{4}}{5\\cdot \\cancel{4}}=\\boxed{\\frac{4}{5}}.\n\\]
"""
import math
import random

class Question():
    def initialization(self):
        self.numerator = random.randint(2, 10000)
        self.denominator = random.randint(2, 10000)

    def solution(self):
        gcd = math.gcd(self.numerator, self.denominator)

        simplified_numerator = self.numerator // gcd
        simplified_denominator = self.denominator // gcd
        if simplified_denominator == 1:
            answer = f"{simplified_numerator}"
        else:
            answer = "\\frac{%d}{%d}" % (simplified_numerator, simplified_denominator)
        return answer

    def generation(self):
        question = "Simplify the fraction $\\frac{%d}{%d}$. Do not express in mixed fraction form." % (self.numerator, self.denominator)
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())