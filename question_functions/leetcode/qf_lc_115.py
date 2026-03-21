import random

class Question():

    def initialization(self):
        self.X = random.randint(1, 10)
        self.Y = random.randint(self.X, 20)

    def solution(self):
        X, Y = self.X, self.Y
        res = 0
        while Y > X:
            if Y % 2 == 0:
                Y //= 2
            else:
                Y += 1
            res += 1
        return res + (X - Y)

    def generation(self):
        question = f"Starting with the number {self.X}, how many operations are required to convert it to {self.Y} using the following operations:\n" \
                   "1. Multiply the number by 2.\n" \
                   "2. Subtract 1 from the number.\n" \
                   "You must minimize the total number of operations."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
