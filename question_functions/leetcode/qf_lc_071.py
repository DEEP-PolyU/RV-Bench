import random

class Question():

    def initialization(self):
        # Generate a random integer within a reasonable range
        self.num = random.randint(-1000, 1000)  # Range: -1000 to 1000

    def sumOfThree(self, num):
        if num % 3 == 0:
            mod = num // 3
            return [mod - 1, mod, mod + 1]
        return []

    def solution(self):
        return self.sumOfThree(self.num)

    def generation(self):
        question = (
            f"Given an integer {self.num}, find three consecutive integers that sum to {self.num}. "
            f"If such integers exist, return them as a list in ascending order. Otherwise, return an empty list."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
