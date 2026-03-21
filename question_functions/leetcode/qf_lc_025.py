import random

class Question():

    def initialization(self):

        self.num_stones = random.randint(1, 4)
        self.stone_values = [random.randint(-10, 10) for _ in range(self.num_stones)]

    def solution(self):
        dp = [0] * 3
        for i in range(len(self.stone_values) - 1, -1, -1):
            dp[i % 3] = max(sum(self.stone_values[i:i + k]) - dp[(i + k) % 3] for k in (1, 2, 3))
        if dp[0] == 0:
            return "False"
        elif dp[0] > 0:
            return "True"
        else:
            return "False"

    def generation(self):
        question = (f"Alice and Bob are playing a game with {self.num_stones} stones, where each stone has a value. "
                    f"The values of the stones are {self.stone_values}. Players take turns, and on each turn, a "
                    f"player can take 1, 2, or 3 stones from the remaining stones. The score of a player is the sum of "
                    f"the values of the stones they have taken. The goal is to end the game with the highest score. "
                    f"Assuming both players play optimally, answer True if Alice can win, otherwise answer False.")
        answer = self.solution()
        return {"Question": question, "Answer": answer}
