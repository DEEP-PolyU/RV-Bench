""" 
Three people are standing on a Cartesian coordinate plane. Robert is standing at point $(4,3)$, Lucy at point $(6,1)$, and Liz at point $(1,7)$. How many units away is the farther person from Robert?

We find the distance the two girls are to Robert by using the distance formula.\nLucy: $\\sqrt{(6-4)^2+(1-3)^2} = \\sqrt{8}$\nLiz: $\\sqrt{(1-4)^2+(7-3)^2}=\\sqrt{25}=5$\nLiz is farther away from Robert, and the distance is $\\boxed{5}$ units.
"""
# S4
import math
import random
class Question():
    def initialization(self):
        self.robert = (random.randint(-10, 10), random.randint(-10, 10))
        self.lucy = (random.randint(-10, 10), random.randint(-10, 10))
        self.liz = (random.randint(-10, 10), random.randint(-10, 10))

    def calculate_distance(self, point1, point2):
        return math.sqrt((point2[0] - point1[0]) ** 2 + (point2[1] - point1[1]) ** 2)

    def solution(self):
        distance_to_lucy = self.calculate_distance(self.robert, self.lucy)
        distance_to_liz = self.calculate_distance(self.robert, self.liz)

        farthest_distance = max(distance_to_lucy, distance_to_liz)
        farthest_distance1 = farthest_distance + 1e-10
        farthest_distance2 = farthest_distance - 1e-10
        return "{:.2f}".format(farthest_distance1) + "; " + "{:.2f}".format(farthest_distance2)

    def generation(self):
        question = f"Three people are standing on a Cartesian coordinate plane. Robert is standing at point ${self.robert}$, Lucy at point ${self.lucy}$, and Liz at point ${self.liz}$. How many units away is the farther person from Robert? Only final answer should be rounded to two decimal places but intermediate results should not be rounded."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())