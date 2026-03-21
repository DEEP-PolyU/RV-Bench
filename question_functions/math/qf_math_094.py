"""
Let $3x^2 + 4x + c = 0.$ What value of $c$ will give us exactly one solution for $x$?

We will have one solution for $x$ when our discriminant is zero. Our discriminant is $b^2 - 4ac = (4)^2 - 4(3)(c) = 16 - 12c.$ Setting this to zero, we have $16 - 12c = 0,$ so $c = \\boxed{\\dfrac{4}{3}}.$
"""

import random

class Question:
    def initialization(self):
        self.a = random.randint(-10, 10)
        while self.a == 0:
            self.a = random.randint(-10, 10)
        self.b = random.randint(-10, 10)

    def solution(self):
        c = (self.b ** 2) / (4 * self.a)
        return "{:.2f}".format(c)

    def generation(self):
        question = f"Let ${self.a}x^2 + {self.b}x + c = 0.$ What value of $c$ will give us exactly one solution for $x$? Only final answer should be rounded to two decimal places but intermediate results should not be rounded."
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}

object = Question()
object.initialization()
print(object.generation())