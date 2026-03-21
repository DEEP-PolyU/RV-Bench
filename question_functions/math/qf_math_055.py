# Q609.py
"""
Question
How many positive three-digit integers are congruent to $7 \\pmod{19}?$
Solution
An integer congruent to $7 \\pmod{19}$ can be written as $19n+7$. Therefore, we have the inequality $$100 \\le 19n+7 \\le 999.$$We solve for the inequality by subtracting each term by $7$ and then dividing by $19$ to get  $$93\\le 19n \\le 992 \\implies \\frac{93}{19} \\le n \\le \\frac{992}{19}.$$The smallest integer greater than $\\frac{93}{19}$ is $5$ and the largest integer less than $\\frac{992}{19}$ is $52$. There are $52-4=\\boxed{48}$ integers from $5$ to $52$ inclusive.
"""
from random import *
import math


# S4.
class Question:
   
    def initialization(self):
        self.coef1 = randint(1, 10)
        self.coef2 = randint(10, 30)
    
    def solution(self):
        num = 0
        s = int((100-self.coef1)/self.coef2) - 10
        t = int ((999-self.coef1)/self.coef2) + 10
        for i in range(s, t):
            if self.coef1 + i*self.coef2 <= 999 and self.coef1 + i*self.coef2 >= 100:
                num += 1
        return num

    def generation(self):
        question = "How many positive three-digit integers are congruent to $%d \\pmod{%d}?$" % (self.coef1, self.coef2)
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())