import random

class Question():

    def initialization(self):
        # Randomly generate num and t within the specified constraints
        self.num = random.randint(1, 20)  # num in the range [1, 20]
        self.t = random.randint(1, 20)    # t in the range [1, 20]

    def solution(self):
        # Calculate the maximum achievable number using the formula num + 2 * t
        return self.num + 2 * self.t

    def generation(self):
        # Generate the problem statement and calculate the answer
        question = (
            f"Given a number {self.num} and an integer {self.t}, you can perform at most {self.t} operations. "
            "Each operation allows you to increment or decrement the number by 1. "
            "What is the maximum achievable number after performing at most these operations?"
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
