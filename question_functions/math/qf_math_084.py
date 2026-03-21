""" 
Determine the average of the integers $71,$ $72,$ $73,$ $74,$ $75.$

The average of any set of integers is equal to the sum of the integers divided by the number of integers. Thus, the average of the integers is $$\\frac{71+72+73+74+75}{5}=\\frac{365}{5}=\\boxed{73}.$$
"""

import random

class Question():
    def initialization(self):
        n = 5
        a = 1
        b = 1000
        self.integers = [random.randint(a, b) for _ in range(n)]
    def solution(self):
        total_sum = sum(self.integers)
        count = len(self.integers)
        average = total_sum / count
        return average

    def generation(self):
        question = f"Determine the average of the integers {self.integers}"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())