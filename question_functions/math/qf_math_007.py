# Q782.py
"""
Question
"How many different rectangles are in the figure? [asy]\ndefaultpen(linewidth(0.8));\ndraw((0,0)--(0,5)--(8,5)--(8,0)--cycle);\ndraw((0,3)--(8,3));\ndraw((6,5)--(6,0));\n[/asy]"
Solution
"We start off with $\\emph{1}$ large rectangle. Then the horizontal and vertical lines together split the large rectangle into $\\emph{4}$ smaller rectangles. In addition, the vertical line by itself splits the large rectangle into $\\emph{2}$ rectangles and the horizontal line by itself splits the large rectangle into $\\emph{2}$ other rectangles. There are $1+4+2+2=\\boxed{9}$ different rectangles in the figure."
"""
from random import *

# S4.
class Question:
   
    def initialization(self):
        self.coef1 = randint(10, 20) + random()
        self.coef2 = randint(10, 20) + random()
        self.coef3 = randint(1, 8) + random()
        self.coef4 = randint(1, 9) + random()

    def solution(self):
        return 9

    def generation(self):
        question = f"How many different rectangles are in the figure? [asy]\ndefaultpen(linewidth(0.8));\ndraw((0,0)--(0,{self.coef2})--({self.coef1},{self.coef2})--({self.coef1},0)--cycle);\ndraw((0,{self.coef3})--({self.coef1},{self.coef3}));\ndraw(({self.coef4},{self.coef2})--({self.coef4},0));\n[/asy]"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())
