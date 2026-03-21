# Q732.py
"""
Question
How many distinct diagonals of a convex pentagon can be drawn?
Solution
"From each vertex $V$, we can draw 2 diagonals: one to each vertex that is not $V$ and does not share an edge with $V$.  There are 5 vertices in a pentagon, so we might be tempted to say the answer is $5\\times 2 = 10$.  However, note that this counts each diagonal twice, one time for each vertex.  Hence there are $\\frac{10}{2} =\\boxed{ 5}$ distinct diagonals in a convex pentagon."
"""
from random import *
import math


# S3.
class Question:
   
    def initialization(self):
        self.polygon_names = [
            "triangle",
            "quadrilateral",
            "pentagon",
            "hexagon",
            "heptagon",
            "octagon",
            "nonagon",
            "decagon",
            "hendecagon",
            "dodecagon",
            "tridecagon",
            "tetradecagon",
            "pentadecagon",
            "hexadecagon"
        ]
        self.coef = choice(self.polygon_names)


    def solution(self):
        ind = self.polygon_names.index(self.coef)
        ind = ind + 3
        return ind * (ind - 3) // 2

    def generation(self):
        question = f"How many distinct diagonals of a convex {self.coef} can be drawn?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())
