# Q687.py
"""
Question
"Let $d$ and $e$ denote the solutions of $2x^2 + 3x - 5=0$. What is the value of $(d-1)(e-1)$?"
Solution
"Since $0 = 2x^2 + 3x -5 = (2x+5)(x-1)$, 
we have $d = -\\frac{5}{2}$ and $e = 1.$
So $(d-1)(e-1) =\\boxed{0}$."
Reason
Solving a 1-variable equation
"""
from random import *

# S3.
class Question:
   
    def initialization(self):
        self.coef1 = randint(1, 10)
        self.coef2 = randint(1, 10)
        self.coef3 = randint(1, 10)

    def solution(self):
        delta = self.coef2**2 - 4*self.coef1*(-1*self.coef3)
        assert delta >= 0, "No real solution"
        x1 = (-self.coef2 + delta**0.5) / (2*self.coef1)
        x2 = (-self.coef2 - delta**0.5) / (2*self.coef1)
        return "{:.2f}".format((x1-1)*(x2-1))

    def generation(self):
        question = f"Let $d$ and $e$ denote the solutions of ${self.coef1}x^2 + {self.coef2}x - {self.coef3}=0$. What is the value of $(d-1)(e-1)$?? Only final answer should be rounded up to two decimal places."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())

