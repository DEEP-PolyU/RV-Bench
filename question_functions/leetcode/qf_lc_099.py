import random

class Question():

    def initialization(self):

        self.a = random.randint(1, 50)
        self.b = random.randint(1, 50)
        self.n = random.randint(1, 10)

    def solution(self):

        a, b, n = self.a, self.b, self.n
        for bt in (2**i for i in range(n)):
            if a * b < (a ^ bt) * (b ^ bt):
                a ^= bt
                b ^= bt
        return a * b % (10**9 + 7)

    def generation(self):

        question = (
            f"Given integers a = {self.a}, b = {self.b}, and n = {self.n}, "
            f"determine the maximum product of a and b after at most n XOR operations, "
            f"where each XOR operation can toggle a bit in both a and b."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
