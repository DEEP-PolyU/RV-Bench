# Q630.py
"""
Question
"A function is defined as $f(x) = x^2 - 3x + 4$. What expression can be used to describe $f(2x)$? Express your answer in simplified form in terms of $x$."
Solution
"We have that\n\\[f(2x) = (2x)^2 - 3(2x) + 4 = \\boxed{4x^2 - 6x + 4}.\\]"
"""
from random import *

# S3.
class Question:
   
    def initialization(self):
        self.coef1 = choice(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'y', 'z'])
        self.coef2 = randint(2, 10)
        self.coef3 = randint(10, 40) + round(random(), 4)
        self.coef4 = randint(2, 10)

    def solution(self):
        result = f"{self.coef4**self.coef2}x^{self.coef2} - {self.coef3*self.coef4}x + 4"
        return result

    def generation(self):
        question = f"A function is defined as ${self.coef1}(x) = x^{self.coef2} - {self.coef3}x + 4$. What expression can be used to describe $f({self.coef4}x)$? Express your answer in simplified form in terms of $x$."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())
