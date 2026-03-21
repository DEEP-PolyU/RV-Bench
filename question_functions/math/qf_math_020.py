"""
Points $A(2,5)$ and $B(10,5)$ are the endpoints of a diameter of a circle graphed in a coordinate plane. How many square units are in the area of the circle? Express your answer in terms of $\\pi$."

"We must find the radius of the circle in order to find the area. We are told that points $A$ and $B$ are the endpoints of a diameter, so we can find the distance between these two points. We could use the distance formula, but since $A$ and $B$ have the same $y$-coordinate, we can see that the distance between them is $10 - 2 = 8$.\n\nSince the diameter has a length of 8, the radius must have length 4. Therefore, the answer is $4^2\\pi = \\boxed{16\\pi}$."
"""


# S3
import math
import random


class Question():
    def initialization(self):
        self.A = (random.randint(-10, 10), random.randint(-10, 10))
        self.B = (random.randint(-10, 10), random.randint(-10, 10))
        
        self.original_problem = "Points $A(2,5)$ and $B(10,5)$ are the endpoints of a diameter of a circle graphed in a coordinate plane. How many square units are in the area of the circle? Express your answer in terms of $\\pi$."
    
    def solution(self):
        # 计算直径（两点之间的距离）
        diameter = ((self.A[0] - self.B[0])**2 + (self.A[1] - self.B[1])**2) ** 0.5
        # 计算半径
        radius = diameter / 2
        area = radius * radius
        area1 = area + 1e-10
        area2 = area - 1e-10
        answer = str("{:.1f}".format(area1)) + "\\pi" + "; " + str("{:.1f}".format(area2)) + "\\pi"
        return answer

    def generation(self):
        question = "Points $A(%d,%d)$ and $B(%d,%d)$ are the endpoints of a diameter of a circle graphed in a coordinate plane. How many square units are in the area of the circle? Express your answer in terms of $\\pi$ and its coefficient should be rounded to one decimal places." % (self.A[0], self.A[1], self.B[0], self.B[1])
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())

