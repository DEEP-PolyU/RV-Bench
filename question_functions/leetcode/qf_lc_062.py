import random
from collections import Counter

class Question():

    def initialization(self):
        # Generate a random number of stones within a reasonable range
        self.num_stones = random.randint(1, 8)  # Number of stones: 1 to 20
        # Generate a random list of stone values within a reasonable range
        self.stones = [random.randint(1, 8) for _ in range(self.num_stones)]

    def stoneGameIX(self, stones):
        cnt = Counter(a % 3 for a in stones)
        if min(cnt[1], cnt[2]) == 0:
            return max(cnt[1], cnt[2]) > 2 and cnt[0] % 2 > 0
        return abs(cnt[1] - cnt[2]) > 2 or cnt[0] % 2 == 0

    def solution(self):
        return self.stoneGameIX(self.stones)

    def generation(self):
        question = (
            f"Given a list of stones with values {self.stones}, determine if Alice can win the game. "
            f"Alice and Bob take turns removing stones from the list, and the sum of the removed stones must be divisible by 3. "
            f"Alice starts first. Return True if Alice can win, otherwise return False."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
