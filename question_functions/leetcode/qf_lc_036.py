import random

class Question():
    def initialization(self):
        n = random.randint(1, 11) * 3  # Ensure the length is a multiple of 3
        self.piles = [random.randint(1, 100) for _ in range(n)]

    def solution(self):
        self.piles.sort()
        n = len(self.piles) // 3
        your_coins = sum(self.piles[n::2])
        return your_coins

    def generation(self):
        question = f"There are 3n piles of coins of varying size, you and your friends will take piles of coins as follows: In each step, you will choose any 3 piles of coins (not necessarily consecutive). Of your choice, Alice will pick the pile with the maximum number of coins. You will pick the next pile with the maximum number of coins. Your friend Bob will pick the last pile. Repeat until there are no more piles of coins. Given an array of integers piles = {self.piles} where piles[i] is the number of coins in the ith pile. Answer the maximum number of coins that you can have."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
