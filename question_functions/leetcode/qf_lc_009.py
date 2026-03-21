import random


class Question:

    def initialization(self):
        self.num_piles = random.randint(2, 6)
        self.piles = [random.randint(1, 20) for _ in range(self.num_piles)]

    def solution(self):
        n = len(self.piles)

        suffix_sum = [0] * n
        suffix_sum[-1] = self.piles[-1]
        for i in range(n - 2, -1, -1):
            suffix_sum[i] = suffix_sum[i + 1] + self.piles[i]

        dp = [[0] * (n + 1) for _ in range(n)]
        for i in range(n - 1, -1, -1):
            for m in range(1, n + 1):
                if i + 2 * m >= n:
                    dp[i][m] = suffix_sum[i]
                else:
                    for x in range(1, 2 * m + 1):
                        dp[i][m] = max(dp[i][m], suffix_sum[i] - dp[i + x][max(m, x)])

        return dp[0][1]

    def generation(self):
        question = (
            f"A game involves {self.num_piles} piles of stones where the piles contain "
            f"{self.piles} stones respectively. Two players take turns, and in each turn, a player "
            f"can take between 1 and 2M piles of stones, where M starts at 1 and increases based on "
            f"the maximum stones taken by the previous player. What is the maximum number of stones "
            f"the first player can collect if both players play optimally?"
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
