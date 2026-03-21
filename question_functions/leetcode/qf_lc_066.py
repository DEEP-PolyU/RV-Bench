import random

class Question:

    def initialization(self):
        # Generate a random integer within a reasonable range
        self.num = random.randint(0, 10000)  # Range: 0 to 10,000

    def isSameAfterReversals(self, num):
        # Check if the number remains the same after double reversal
        return num == 0 or num % 10 != 0  # Corrected logic

    def solution(self):
        return self.isSameAfterReversals(self.num)

    def generation(self):
        question = (
            f"Given an integer {self.num}, determine if it is the same after being reversed twice. "
            f"Return True if the number remains the same after double reversal, otherwise return False."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
