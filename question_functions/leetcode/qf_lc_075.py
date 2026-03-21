import random

class Question():

    def initialization(self):
        # Generate a random integer within a reasonable range
        self.n = random.randint(4, 100)  # Range: 4 to 100

    def solution(self):
        # The answer is always False for this problem
        return False

    def generation(self):
        question = (
            f"Is the number {self.n} strictly palindromic? A strictly palindromic number is a number that is palindromic in every base from 2 to {self.n - 2}. "
            f"Return True if it is strictly palindromic, otherwise return False."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
