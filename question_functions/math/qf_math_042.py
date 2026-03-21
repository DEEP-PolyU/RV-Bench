"""
A rectangular box has volume 216.  Find the smallest possible surface area of the box.

Let $a,$ $b,$ and $c$ be the dimensions of the box, so $abc = 216.$  Then the surface area is\n\\[2(ab + ac + bc).\\]By AM-GM,\n\\[ab + ac + bc \\ge 3 \\sqrt[3]{(ab)(ac)(bc)} = 3 \\sqrt[3]{a^2 b^2 c^2} = 108,\\]so $2(ab + ac + bc) \\ge 216.$\n\nEquality occurs when $a = b = c = 6,$ so the smallest possible surface area is $\\boxed{216}.$
"""

import random
import math

class Question:
    def initialization(self):
        self.area = random.choice([1, 8, 27, 64, 125, 216, 343, 512, 729, 1000])

    def solution(self):
        answer = math.pow(math.pow(self.area, 2), 1/3) * 6
        return "{:.0f}".format(answer)

    def generation(self):
        question = f"A rectangular box has volume {self.area}.  Find the smallest possible surface area of the box."
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}

object = Question()
object.initialization()
print(object.generation())