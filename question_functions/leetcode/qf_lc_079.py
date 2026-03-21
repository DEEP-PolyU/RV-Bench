import random

class Question():

    def initialization(self):
        # Generate a random number of slices (n) for the circle
        self.n = random.randint(1, 6)  # n up to 12 to keep it manageable

    def solution(self):
        if self.n == 1:
            return 0
        return self.n if self.n % 2 else self.n // 2

    def generation(self):
        question = (
            f"A circle is to be divided into {self.n} equal slices. What is the minimum number of straight cuts required to achieve this?"
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
