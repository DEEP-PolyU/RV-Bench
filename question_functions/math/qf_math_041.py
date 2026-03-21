"""
Compute the number $\\left( \\frac{r}{s} \\right)^3$ if $r$ and $s$ are non-zero numbers satisfying\n\\[\\frac{1}{r + s} = \\frac{1}{r} + \\frac{1}{s}.\\]

Multiplying both sides by $rs(r + s),$ we get\n\\[rs = s(r + s) + r(r + s).\\]This simplifies to $r^2 + rs + s^2 = 0.$  Then\n\\[(r - s)(r^2 + rs + s^2) = 0,\\]which expands as $r^3 - s^3 = 0.$  Therefore, $\\left( \\frac{r}{s} \\right)^3 = \\boxed{1}.$
"""

import random

class Question:
    def initialization(self):
        self.i = random.randint(1, 10)
        self.e = 3 * self.i

    def solution(self):
        
        return 1

    def generation(self):
        question = "Compute the number $\\left( \\frac{r}{s} \\right)^%d$ if $r$ and $s$ are non-zero numbers satisfying\n\\[\\frac{1}{r + s} = \\frac{1}{r} + \\frac{1}{s}.\\]" % self.e
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}

object = Question()
object.initialization()
print(object.generation())