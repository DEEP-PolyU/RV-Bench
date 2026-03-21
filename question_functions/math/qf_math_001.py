# Q720.py
"""
Question
"If $\\frac{1}{x} + \\frac{1}{y} = \\frac{1}{z}$, find the value of $y$ when $x = 25$ and $z = 24$."
Solution
"We have $\\frac{1}{25} + \\frac{1}{y} = \\frac{1}{24}$, so  \\[\\frac{1}{y} = \\frac{1}{24} - \\frac{1}{25} = \\frac{25}{600} - \\frac{24}{600} = \\frac{1}{600},\\] which means $y=\\boxed{600}$."
"""
from random import *

# S4.
class Question:
   
    def initialization(self):
    
        self.coef1 = randint(10, 30)
        self.coef2 = randint(31, 50)
       
    def solution(self):
        y = 1 / (1 / self.coef2 - 1 / self.coef1)
        y1 = y + 1e-10
        y2 = y - 1e-10
        return "{:.2f}".format(y1) + "; " + "{:.2f}".format(y2)

    def generation(self):
        question = "If $\\frac{1}{x} + \\frac{1}{y} = \\frac{1}{z}$, find the value of $y$ when $x = %d$ and $z = %d$. Only final answer should be rounded to two decimal places but intermediate results should not be rounded." % (self.coef1, self.coef2)
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())
