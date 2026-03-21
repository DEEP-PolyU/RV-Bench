
""" 
How many units long is a segment whose endpoints are $(-4,1)$ and $(1,13)$?

We use the distance formula: $\\sqrt{(-4 - 1)^2 + (1 - 13)^2},$ which is $\\sqrt{25 + 144} = \\sqrt{169} = \\boxed{13}$.\n\n- OR -\n\nWe note that the points $(-4,1)$, $(1,13)$, and $(1,1)$ form a right triangle with legs of length 5 and 12. $(5,12,13)$ is a Pythagorean triple, so the hypotenuse has length $\\boxed{13}$.
"""

# Q421.py
import math
import random

# S3.
class Question:
    def initialization(self):
        self.a1 = random.randint(-10, 10)
        self.b1 = random.randint(-10, 10)
        self.point1 = (self.a1, self.b1)
        self.a2 = random.randint(-10, 10)
        self.b2 = random.randint(-10, 10)
        self.point2 = (self.a2, self.b2)

    def solution(self):
        x1, y1 = self.point1
        x2, y2 = self.point2
        distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
        return distance

    def generation(self):
        distance = self.solution()
        question = f"How many units long is a segment whose endpoints are {self.point1} and {self.point2}? Only final answer should be rounded to two decimal places but intermediate results should not be rounded."
        answer = "{:.2f}".format(distance)
        return {"Question": question, "Answer": answer}

object = Question()
object.initialization()
print(object.generation())