""" 
How many odd perfect squares are between 5 and 211?

Since $2^2 < 5 < 3^2$ and $13^2 < 211 < 15^2$, we have the list $3^2,5^2,7^2,\\ldots,13^2$, which has the same number of elements as $3,5,7,\\ldots,13$, which has $\\boxed{6}$ elements.
"""

import math
import random

class Question():
    def initialization(self):
        self.n1 = random.randint(1, 100)
        self.n2 = random.randint(self.n1+1, 1000)
    def solution(self):
        odd_squares = []

        start_sqrt = math.ceil(math.sqrt(self.n1))
        end_sqrt = math.floor(math.sqrt(self.n2))

        for n in range(start_sqrt, end_sqrt + 1):
            perfect_square = n ** 2
            if self.n1 <= perfect_square <= self.n2 and perfect_square % 2 != 0:
                odd_squares.append(perfect_square)

        return len(odd_squares)

    def generation(self):
        question = f"How many odd perfect squares are between {self.n1} and {self.n2}?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())