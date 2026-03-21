import random
from functools import lru_cache

class Question():

    def initialization(self):
        # Generate a random number of floors within a reasonable range
        self.n = random.randint(1, 100)  # Number of floors: 1 to 100

    @lru_cache(maxsize=None)
    def twoEggDrop(self, n: int) -> int:
        return min((1 + max(i - 1, self.twoEggDrop(n - i)) for i in range(1, n)), default=1)

    def solution(self):
        return self.twoEggDrop(self.n)

    def generation(self):
        question = (
            f"You are given a building with {self.n} floors and 2 eggs. "
            f"Determine the minimum number of attempts needed to find the critical floor "
            f"(the highest floor from which an egg can be dropped without breaking). "
            f"Answer the minimum number of attempts."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
