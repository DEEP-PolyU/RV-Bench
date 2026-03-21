""" 
Convert $852_9$ to base 10.

We have that $852_9 = 8(9^2) +5(9^1)+ 2(9^0) = 8(81)+5(9)+2(1)=648 + 45 + 2 = \\boxed{695}$.
"""

import random

# S3
class Question:
    def initialization(self):
        self.number_base9 = str(random.randint(100, 888))

    def solution(self):
        base_10_value = 0
        power = len(self.number_base9) - 1
        for digit in self.number_base9:
            base_10_value += int(digit) * (9 ** power)
            power -= 1
        return base_10_value

    def generation(self):
        question = f"Convert ${self.number_base9}_9$ to base 10."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())