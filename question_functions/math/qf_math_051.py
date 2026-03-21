""" 
What's the largest 3-digit base 14 integer?  Express your answer in base 10.

The largest three-digit base 14 integer is 1 less than the smallest four-digit base 14 integer, which is $$ 1000_{14} = 1 \\cdot 14^3 = 2744. $$Thus, the largest three-digit base 14 integer is $2744 - 1 = \\boxed{2743}$.
"""

import random

# S2
class Question:
    def initialization(self):
        self.base = random.randint(2, 20)

    def solution(self):
        # Calculate the largest 3-digit number in the given base and convert it to base 10
        largest_base_n = (self.base - 1) * (self.base ** 2) + (self.base - 1) * (self.base ** 1) + (self.base - 1)
        return largest_base_n

    def generation(self):
        question = f"What's the largest 3-digit base {self.base} integer? Express your answer in base 10."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())