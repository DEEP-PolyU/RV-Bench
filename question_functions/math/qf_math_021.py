""" 
An isosceles trapezoid has sides of length 4 cm, 10 cm, 16 cm and 10 cm. What is the area of this trapezoid, in square centimeters?

We drop an altitude from either vertex of the shorter base, forming a right triangle with hypotenuse of length 10 and one leg of length $(16 - 4)\/2 = 6$. The remaining leg, which is the height of the trapezoid, is thus 8.\n\nTherefore, the area of the trapezoid is $\\frac{4 + 16}{2}\\cdot 8 = \\boxed{80}$ square centimeters.
"""

import random
import math
# S2
class Question:
    def initialization(self):
        # Randomize the side lengths
        self.shorter_base = random.randint(6, 10)
        self.longer_base = random.randint(15, 20)
        self.leg = random.randint(8, 12)
        

    def solution(self):
        # Calculate the height of the trapezoid
        # The height can be found using the Pythagorean theorem in the right triangle formed by the height, half the difference of the bases, and the leg.
        difference_in_bases = self.longer_base - self.shorter_base
        half_difference = difference_in_bases / 2
        height = math.sqrt(self.leg**2 - half_difference**2)

        # Calculate the area of the trapezoid
        area = (1/2) * (self.shorter_base + self.longer_base) * height
        return area

    def generation(self):
        # Generate the problem statement
        question = f"An isosceles trapezoid has sides of length {self.shorter_base} cm, {self.leg} cm, {self.longer_base} cm, and {self.leg} cm. What is the area of this trapezoid, in square centimeters? Only final answer should be rounded to two decimal places but intermediate results should not be rounded."

        # Generate the answer
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer:.2f}"}

object = Question()
object.initialization()
print(object.generation())

