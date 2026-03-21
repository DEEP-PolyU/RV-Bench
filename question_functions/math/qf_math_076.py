"""
What is the largest multiple of 37 which is less than 800?

Dividing 800 by 37 gives a quotient of 21 with a remainder of 23. In other words,  \\[\n800 = 37 \\cdot 21 + 23.\n\\]Thus $37\\cdot 21 = \\boxed{777}$ is the largest multiple of 37 which is less than 800.
"""
import random

class Question():

    def initialization(self):
        self.a = random.randint(1, 100)
        self.b = random.randint(self.a, 1000)
    def solution(self):
        
        quotient = self.b // self.a
        largest_multiple = quotient * self.a
        return largest_multiple

    def generation(self):
        question = f"What is the largest multiple of {self.a} which is less than {self.b}?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())