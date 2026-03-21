import random
import math
from functools import lru_cache

class Question:

    def initialization(self):
        # Initialize the number of elements in the array (must be even, as per constraints)
        self.m = random.randint(1, 3) * 2  # Ensures m is even and between 2 and 12
        # Generate a list of random integers within a reasonable range
        self.nums = [random.randint(1, 8) for _ in range(self.m)]

    def gcd(self, x, y):
        return math.gcd(x, y)

    @lru_cache(maxsize=None)
    def dp(self, op, mask):
        if op == self.m // 2 + 1:
            return 0

        ans = 0
        for i in range(self.m):
            if (mask >> i) & 1:
                continue
            for j in range(i + 1, self.m):
                if (mask >> j) & 1:
                    continue

                new_mask = (1 << i) | (1 << j) | mask
                score = op * self.gcd(self.nums[i], self.nums[j]) + self.dp(op + 1, new_mask)
                ans = max(ans, score)
        return ans

    def solution(self):
        return self.dp(1, 0)

    def generation(self):
        self.initialization()
        question = f"You are given an array of {self.m} positive integers: {self.nums}. " \
                   f"In each operation, you select two numbers from the array, compute their greatest common divisor (GCD), " \
                   f"and add the product of the GCD and the operation number to your score. " \
                   f"After performing {self.m // 2} operations, answer the maximum score you can achieve."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

if __name__ == "__main__":
    generator = Question()
    generator.initialization()
    question_data = generator.generation()
    print(question_data["Question"])
    print(question_data["Answer"])