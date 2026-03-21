""" 
In right triangle $ABC$, we have $AB = 10$, $BC = 24$, and $\\angle ABC = 90^\\circ$. If $M$ is on $\\overline{AC}$ such that $\\overline{BM}$ is a median of $\\triangle ABC$, then what is $\\cos \\angle ABM$?

[asy]\npair A,B,C,M;\nB = (0,0);\nA = (0,10);\nC = (24,0);\nM = (A+C)\/2;\ndraw(M--B--A--C--B);\nlabel(\"$B$\",B,SW);\nlabel(\"$A$\",A,N);\nlabel(\"$C$\",C,SE);\nlabel(\"$M$\",M,NE);\ndraw(rightanglemark(C,B,A,30));\n[\/asy]\n\nThe Pythagorean Theorem gives us $AC = \\sqrt{AB^2 + BC^2} = \\sqrt{100+576} = \\sqrt{676}=26$.\n\nThe median to the hypotenuse of a right triangle has length half the hypotenuse, so $BM = AM$, which means $\\angle ABM = \\angle BAM$.  Therefore, we have $\\cos \\angle ABM = \\cos \\angle BAM = \\cos\\angle BAC = \\frac{AB}{AC} = \\frac{10}{26} = \\boxed{\\frac{5}{13}}$.
"""
import math
import random
from sympy import * 
from sympy.simplify import simplify

# S2
class Question:
    def initialization(self):
        self.AB = random.randint(5, 30)
        self.BC = random.randint(5, 30)

    def solution(self):
        AC = math.sqrt(self.AB**2 + self.BC**2)
        BM = AC / 2
        answer = (self.AB / 2) / BM
        return "{:.2f}".format(answer)

    def generation(self):
        question = "In right triangle $ABC$, we have $AB = {%d}$, $BC = {%d}$, and $\\angle ABC = 90^\\circ$. If $M$ is on $\\overline{AC}$ such that $\\overline{BM}$ is a median of $\\triangle ABC$, then what is $\\cos \\angle ABM$? Only final answer should be rounded to two decimal places but intermediate results should not be rounded." % (self.AB, self.BC)
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}

object = Question()
object.initialization()
print(object.generation())
