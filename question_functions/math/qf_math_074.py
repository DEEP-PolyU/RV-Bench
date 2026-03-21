""" 
What is the largest prime factor of 1391?

Since $91 = 13\\cdot 7$, we find that \\[1391 = 1300 + 91 = 13\\cdot 100 + 13\\cdot 7 = 13(100+7) = 13\\cdot 107.\\]Since 107 is prime, the largest prime factor of 1391 is $\\boxed{107}$.
"""
import random

class Question():
    def initialization(self):
        self.n = random.randint(1, 1000)
    def solution(self):
        
        factor = 2
        largest_factor = 1

        while factor * factor <= self.n:
            if self.n % factor == 0:
                largest_factor = factor
                self.n //= factor
            else:
                factor += 1

        if self.n > 1:
            largest_factor = self.n

        return largest_factor

    def generation(self):
        question = f"What is the largest prime factor of {self.n}?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())