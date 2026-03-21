import random

class Question():

    def initialization(self):
        # Generate random variables within reasonable ranges
        self.target = random.randint(1, 1000)  # Target score: 1 to 1000
        self.k = random.randint(1, 20)  # Maximum number of doubling operations: 1 to 20

    def minMoves(self, target, k):
        res = 0
        while target > 1 and k > 0:
            res += 1 + target % 2
            k -= 1
            target >>= 1
        return target - 1 + res

    def solution(self):
        return self.minMoves(self.target, self.k)

    def generation(self):
        question = (
            f"Given a target score of {self.target} and a maximum of {self.k} doubling operations, "
            f"calculate the minimum number of moves required to reach the target score. "
            f"In each move, you can either increment the current score by 1 or double it (if you have remaining doubling operations)."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
