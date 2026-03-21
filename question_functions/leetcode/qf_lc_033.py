import random

class Question():
    def initialization(self):
        self.low = random.randint(0, 1000)
        self.high = random.randint(self.low, 2000)

    def solution(self):
        if self.low % 2 == 0 and self.high % 2 == 0:
            return (self.high - self.low) // 2
        else:
            return (self.high - self.low) // 2 + 1

    def generation(self):
        question = f"Given two non-negative integers low = {self.low} and high = {self.high}. Answer the count of odd numbers between low and high (inclusive)."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
