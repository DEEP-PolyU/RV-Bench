import random

class Question():

    def initialization(self):
        self.piles = [random.randint(1, 10) for _ in range(random.randint(2, 8))]

    def solution(self):
        n = len(self.piles)
        dp = [[(0, 0)] * n for _ in range(n)]

        for left in range(n - 1, -1, -1):
            for right in range(left, n):
                if left == right:
                    dp[left][right] = (self.piles[left], 0)
                    continue

                pickLeft = dp[left + 1][right]
                pickRight = dp[left][right - 1]
                if self.piles[left] + pickLeft[1] > self.piles[right] + pickRight[1]:
                    dp[left][right] = (self.piles[left] + pickLeft[1], pickLeft[0])
                else:
                    dp[left][right] = (self.piles[right] + pickRight[1], pickRight[0])

        aliceScore, leeScore = dp[0][n - 1]
        return aliceScore > leeScore

    def generation(self):
        question = (f"Given piles of stones {self.piles}, two players (Alice and Lee) take turns picking stones from "
                    f"either the start or end of the row. Alice starts first. Determine if Alice can always win assuming "
                    f"both players play optimally. Answer True if Alice wins the game, or False if Bob wins.")
        answer = "True" if self.solution() else "False"
        return {"Question": question, "Answer": answer}
