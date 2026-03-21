import random
from math import gcd

class Question():

    def initialization(self):
        # Generate two random integers within a reasonable range
        self.a = random.randint(1, 100)  # Range: 1 to 100
        self.b = random.randint(1, 100)  # Range: 1 to 100

    def solution(self):
        count = 0
        temp = min(self.a, self.b)
        for i in range(1, temp + 1):
            if self.a % i == 0 and self.b % i == 0:
                count += 1
        return count

    def generation(self):
        question = (
            f"Given two integers {self.a} and {self.b}, find the number of common factors of both numbers. "
            f"A common factor is an integer that divides both {self.a} and {self.b} without leaving a remainder."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
