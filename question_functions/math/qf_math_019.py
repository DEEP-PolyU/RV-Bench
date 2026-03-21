# Q665.py
"""
Question
"How many units are in the sum of the lengths of the three altitudes in a triangle with sides $7,$ $24,$ and $25$? Express your answer as a decimal to the nearest hundredth."
Solution
"We recognize 7, 24, and 25 as a Pythagorean triple. That means the area of the triangle is $\\frac{1}{2} \\cdot 7 \\cdot 24 = 84.$ The altitudes are then easy to find: $\\frac{2 \\cdot 84}{7},$ $\\frac{2 \\cdot 84}{24},$ and $\\frac{2 \\cdot 84}{25}.$ Then, our answer is $\\frac{168}{7} + \\frac{168}{24} + \\frac{168}{25} = \\boxed{37.72}.$"
"""
from random import *

# S6.
class Question:
   
    def initialization(self):
    
        self.coef1 = randint(10, 100)
        self.coef2 = randint(10, 100)
        self.coef3 = randint(10, 100)
    
        while not (self.coef1 + self.coef2 > self.coef3 and self.coef1 + self.coef3 > self.coef2 and self.coef2 + self.coef3 > self.coef1):
            self.coef1 = randint(10, 100)
            self.coef2 = randint(10, 100)
            self.coef3 = randint(10, 100)
    
    def solution(self):
        p = (self.coef1 + self.coef2 + self.coef3) / 2
        S = p * (p - self.coef1) * (p - self.coef2) * (p - self.coef3)
        S = S ** 0.5
        H = 2 * S / self.coef1 + 2 * S / self.coef2 + 2 * S / self.coef3
        H1 = H + 1e-10
        H2 = H - 1e-10
        return "{:.2f}".format(H1) + "; " + "{:.2f}".format(H2)

    def generation(self):
        question = f"How many units are in the sum of the lengths of the three altitudes in a triangle with sides ${self.coef1},$ ${self.coef2},$ and ${self.coef3}$? Only final answer should be rounded to two decimal places but intermediate results should not be rounded."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())