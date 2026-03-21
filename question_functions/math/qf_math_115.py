# Q740.py
"""
Question
"Given the equations $3x+y=17,5y+z=14$ and $3x+5z=41$, what is the value of the sum $x+y+z$?" 
Solution
"Sum all three equations to find that $6x+6y+6z=17+14+41$, from which $x+y+z=72/6=\\boxed{12}$."
Reason
Solving a 3-variable equation
"""
from random import *

# S6.
class Question:
   
    def initialization(self):
        self.coef1 = randint(1, 50)
        self.coef2 = randint(1, 50)
        self.coef3 = randint(1, 50)

    def solution(self):
        x = (25 * self.coef1 - 5 * self.coef2 + self.coef3) / 78
        y = self.coef1 - 3 * x
        z = self.coef2 - 5 * y
        answer = x + y + z
        answer1 = answer + 1e-10
        answer2 = answer - 1e-10
        return "{:.2f}".format(answer1) + "; " + "{:.2f}".format(answer2)

    def generation(self):
        question = f"Given the equations $3x+y={self.coef1},5y+z={self.coef2}$ and $3x+5z={self.coef3}$, what is the value of the sum $x+y+z$? Only final answer should be rounded to two decimal places but intermediate results should not be rounded."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())
