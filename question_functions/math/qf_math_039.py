# Q666.py
"""
Question
"Let $f(x)$ and $g(x)$ be odd functions.  Is $f(x) g(x)$ even, odd, or neither?\n\nEnter \"odd\", \"even\", or \"neither\"."
Solution
"Since $f(x)$ and $g(x)$ are odd functions,\n\\[f(-x)g(-x) = (-f(x))(-g(x)) = f(x)g(x),\\]so $f(x) g(x)$ is an $\\boxed{\\text{even}}$ function."
"""
from random import *

# S3.
class Question:
   
    def initialization(self):
    
        self.coef1 = choice(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm'])
        self.coef2 = choice(['n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'y', 'z'])
        self.coef3 = choice(['odd', 'even'])
        self.coef4 = choice([f'{self.coef1}(x) + {self.coef2}(x)', f'{self.coef1}(x) - {self.coef2}(x)',
                            f'{self.coef1}(x) * {self.coef2}(x)', f'{self.coef1}(x) / {self.coef2}(x)',
                            f'{self.coef1}(x)^{self.coef2}(x)', f'{self.coef1}[{self.coef2}(x)]'])

    def solution(self):
        if self.coef3 == 'odd':
            if self.coef4 == f'{self.coef1}(x) + {self.coef2}(x)':
                return 'odd'
            elif self.coef4 == f'{self.coef1}(x) - {self.coef2}(x)':
                return 'odd'
            elif self.coef4 == f'{self.coef1}(x) * {self.coef2}(x)':
                return 'even'
            elif self.coef4 == f'{self.coef1}(x) / {self.coef2}(x)':
                return 'even'
            elif self.coef4 == f'{self.coef1}(x)^{self.coef2}(x)':
                return 'neither'
            elif self.coef4 == f'{self.coef1}[{self.coef2}(x)]':
                return 'even'
        elif self.coef3 == 'even':
            return 'even'

    def generation(self):
        question = f"Let ${self.coef1}(x)$ and ${self.coef2}(x)$ be {self.coef3} functions.  Is ${self.coef4}$ even, odd, or neither?\n\nEnter \"odd\", \"even\", or \"neither\"."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())
