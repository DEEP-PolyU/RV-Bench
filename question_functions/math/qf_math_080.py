""" 
Convert $\\frac{63}{5}$ to a mixed number.

When we divide 63 by 5, we get a quotient of 12 and a remainder or 3. In other words, $63=12 \\cdot 5 + 3$. Substituting this into our fraction, we find \\begin{align*}\n\\frac{63}{5} &= \\frac{12 \\cdot 5 + 3}{5} \\\\\n&=\\frac{12 \\cdot 5}{5} + \\frac{3}{5} \\\\\n&=\\frac{12 \\cdot \\cancel{5}}{\\cancelto{1}{5}} + \\frac{3}{5} \\\\\n&=12 + \\frac{3}{5} \\\\\n&=\\boxed{12\\frac{3}{5}}.\n\\end{align*}
"""

from sympy import *
from random import *
from fractions import Fraction
# 25.
class Question:
    def initialization(self):
        while True:
            self.numerator = randint(20, 100)
            self.denominator = randint(2, 10)
            if self.numerator % self.denominator != 0:
                break

    def solution(self):
        whole_part = self.numerator // self.denominator
        numerator = self.numerator % self.denominator
        frac = Fraction(numerator, self.denominator)
        return "%d\\frac{%d}{%d}" % (whole_part, frac.numerator, frac.denominator)

    def generation(self):
        problem = "Convert $\\frac{%d}{%d}$ to a mixed number." % (self.numerator, self.denominator)
        mixed_number = self.solution()
        return {"Question": problem, "Answer": mixed_number}

object = Question()
object.initialization()
print(object.generation())