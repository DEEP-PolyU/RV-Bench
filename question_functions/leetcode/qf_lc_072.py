import random

class Question():

    def initialization(self):
        # Generate two random integers within a reasonable range
        self.num1 = random.randint(-1000, 1000)  # Range: -1000 to 1000
        self.num2 = random.randint(-1000, 1000)  # Range: -1000 to 1000

    def solution(self):
        return self.num1 + self.num2

    def generation(self):
        question = (
            f"Given two integers {self.num1} and {self.num2}, return their sum."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}