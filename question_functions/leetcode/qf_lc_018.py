import random

class Question():

    def initialization(self):

        self.n = random.randint(2, 10)

    def solution(self):
        return [i * 2 - self.n + 1 for i in range(self.n)]

    def generation(self):
        question = f"Generate {self.n} unique integers that sum up to 0."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
