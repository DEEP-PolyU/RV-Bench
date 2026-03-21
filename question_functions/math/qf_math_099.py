""" 
A right triangle has two sides of length $6$ units each.  What is the area of the triangle, in square units?

The two lengths of 6 units must be the two bases of the right triangle, because the hypotenuse in a right triangle must be longer than each base. Thus, the area of the triangle is $\\frac{6\\cdot6}{2}=\\boxed{18}$ square units.
"""

import random

class Question():
    def initialization(self):
        self.n = random.randint(1, 100)
    def solution(self):
        area = 0.5 * self.n * self.n
        if area % 1 == 0:
            return int(area)
        else:
            return area

    def generation(self):
        question = f"A right triangle has two sides of length {self.n} units each.  What is the area of the triangle, in square units?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())