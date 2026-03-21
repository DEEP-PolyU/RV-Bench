import random
import math

class Question():

    def initialization(self):

        self.number = random.randint(10, 1000)

    def solution(self):
        def closest_divisors(x):
            for a in range(int((x + 2)**0.5), 0, -1):
                if (x + 1) % a == 0:
                    return [a, (x + 1) // a]
                if (x + 2) % a == 0:
                    return [a, (x + 2) // a]

        return closest_divisors(self.number)

    def generation(self):

        question = (f"Given a number {self.number}, find two integers whose product is closest to either "
                    f"{self.number + 1} or {self.number + 2} and answer them in any order.")
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

