import random
from itertools import accumulate

class Question():

    def initialization(self):
        # Generate a random number of stones within a reasonable range
        self.num_stones = random.randint(2, 7)  # Number of stones: 2 to 10
        # Generate a random list of stone values within a reasonable range
        self.stones = [random.randint(-10, 10) for _ in range(self.num_stones)]

    def stoneGameVIII(self, stones):
        ans = sum(stones)
        for num in list(accumulate(stones))[::-1][1:-1]:
            ans = max(ans, num - ans)
        return ans

    def solution(self):
        return self.stoneGameVIII(self.stones)

    def generation(self):
        question = (
            f"Given a list of stones with values {self.stones}, determine the maximum score difference "
            f"that the first player can achieve over the second player in the stone game. "
            f"The game rules are as follows: "
            f"1. Players take turns removing stones from the pile. "
            f"2. The first player removes one stone, and each subsequent move removes one more stone than the previous move. "
            f"3. The game ends when there are no more stones to remove. "
            f"Answer the maximum score difference."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
