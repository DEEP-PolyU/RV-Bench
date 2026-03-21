import random
import math
from functools import lru_cache

class Question():

    def initialization(self):

        self.num_houses = random.randint(1, 5)
        self.k = random.randint(1, min(self.num_houses, 5))
        self.houses = sorted([random.randint(1, 20) for _ in range(self.num_houses)])

    def solution(self):
        n = len(self.houses)
        costs = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                median_pos = self.houses[(i + j) // 2]
                for m in range(i, j + 1):
                    costs[i][j] += abs(median_pos - self.houses[m])

        @lru_cache(maxsize=None)
        def dp(k, i):
            if k == 0 and i == n:
                return 0
            if k == 0 or i == n:
                return math.inf
            ans = math.inf
            for j in range(i, n):
                cost = costs[i][j]  # Try to put a mailbox among house[i:j]
                ans = min(ans, cost + dp(k - 1, j + 1))
            return ans

        return dp(self.k, 0)

    def generation(self):
        question = (f"Given the positions of {self.num_houses} houses at {self.houses} and {self.k} mailboxes, allocate "
                    f"the mailboxes such that the total distance between each house and its nearest mailbox is minimized. "
                    f"What is the minimum total distance?")
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
