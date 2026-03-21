import random
from math import isqrt
import math
from functools import cache

class Question():
    def initialization(self):
        self.n = random.randint(1, 20)

    def solution(self):
        # Dynamic programming to determine if Alice wins
        @cache
        def dp(player: int, stones: int) -> int:
            sqrt = int(math.sqrt(stones))
            for i in range(sqrt, 0, -1):
                if i ** 2 == stones or not dp(player ^ 1, stones - i ** 2): return True
            return False
        return dp(0, self.n)

    def generation(self):
        question = f"Alice and Bob take turns playing a game, with Alice starting first. Initially, there are {self.n} stones in a pile. On each player's turn, that player makes a move consisting of removing any non-zero square number of stones in the pile. If a player cannot make a move, he/she loses the game. Given a positive integer {self.n}, answer True if and only if Alice wins the game otherwise answer False, assuming both players play optimally."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
