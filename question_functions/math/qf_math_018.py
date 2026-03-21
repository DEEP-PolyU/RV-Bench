""" 
Two sides of scalene $\\bigtriangleup ABC$ measure $3$ centimeters and $5$ centimeters. How many different whole centimeter lengths are possible for the third side?

Using the Triangle Inequality, we see that the third side of a triangle with sides $3\\text{ cm}$ and $5\\text{ cm}$ must be larger than $2\\text{ cm}$ but smaller than $8\\text{ cm}.$ If the third side must be a whole centimeter length, and the triangle is scalene, that means that the only possible lengths for the third side are: $4\\text{ cm},$ $6\\text{ cm},$ and $7\\text{ cm}.$ That makes $\\boxed{3}$ possible lengths for the third side.
"""
import random
# S3
class Question:
    def initialization(self):
        while True:
            self.side1 = random.randint(3, 20)
            self.side2 = random.randint(3, 20)
            if self.side1 != self.side2:
                break

    def solution(self):

        min_length = abs(self.side1 - self.side2) + 1
        max_length = self.side1 + self.side2 - 1  
        answer = len(range(min_length, max_length)) + 1
        if min_length <= self.side1 and self.side1 <= max_length:
            answer -= 1
        if min_length <= self.side2 and self.side2 <= max_length:
            answer -= 1
        return answer

    def generation(self):
        question = f"Two sides of scalene $\\bigtriangleup ABC$ measure ${self.side1}$ centimeters and ${self.side2}$ centimeters. How many different whole centimeter lengths are possible for the third side?"
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}

object = Question()
object.initialization()
print(object.generation())

