import random
import math

class Question:

    def initialization(self):

        self.N = random.randint(1, 5)
        self.L = random.randint(self.N, 6)
        self.K = random.randint(0, self.N - 1)

    def solution(self):
        N, L, K = self.N, self.L, self.K

        dp = [[0 for _ in range(L + 1)] for _ in range(N + 1)]

        for i in range(K + 1, N + 1):
            for j in range(i, L + 1):
                if i == j or i == K + 1:
                    dp[i][j] = math.factorial(i)
                else:
                    dp[i][j] = dp[i - 1][j - 1] * i + dp[i][j - 1] * (i - K)

        return dp[N][L] % (10**9 + 7)

    def generation(self):
        question = (
            f"Given {self.N} different songs, you need to create a playlist of length {self.L}. "
            f"Each song must appear at least once, and a song can only be replayed after at least {self.K} other songs have been played. "
            f"How many different playlists can be created?"
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}