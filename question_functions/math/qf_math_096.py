# Q600.py
"""
Question
"If $2x+3y = 4$ and $y = 34$, what is the value of $x$?"
Solution
"Substituting $y$, we obtain $2x+3(34) = 4$. 
Solving for $x$, we obtain:\n\n
\\begin{align*}\n2x+3(34) &= 4\\\\\n\\Rightarrow \\qquad 2x + 102 &= 4\\\\\n\
\Rightarrow \\qquad 2x &= -98\\\\\n\
\Rightarrow \\qquad x &= \\boxed{-49}\n\\end{align*}"
Reason
Solving a 2-variable equation
"""
from random import *

# S4.
class Question:
   
    def initialization(self):
        self.coef1 = randint(1, 10)
        self.coef2 = randint(1, 10)
        self.coef3 = randint(1, 10)
        self.coef4 = randint(1, 10)

    def solution(self):
        x = (self.coef3 - self.coef2 * self.coef4) / self.coef1
        x1 = x + 1e-10
        x2 = x - 1e-10
        return "{:.2f}".format(x1) + "; " + "{:.2f}".format(x2)

    def generation(self):
        question = f"If ${self.coef1}x+{self.coef2}y = {self.coef3}$ and $y = {self.coef4}$, what is the value of $x$? Only final answer should be rounded to two decimal places but intermediate results should not be rounded."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())
