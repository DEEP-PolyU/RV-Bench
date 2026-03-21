import random

class Question():

    def initialization(self):
        self.x = random.randint(1, 50)
        self.base = random.choice([2, -2])

    def solution(self):
        res = []
        x = self.x
        base = self.base

        while x:
            res.append(x & 1)
            if base == -2:
                x = -(x >> 1)
            else:
                x = x >> 1

        return "".join(map(str, res[::-1] or [0]))

    def generation(self):
        question = (
            f"Convert the number {self.x} into its representation in base {self.base}."
        )
        answer = self.solution()
        return {"Question": question, "Answer": answer}
