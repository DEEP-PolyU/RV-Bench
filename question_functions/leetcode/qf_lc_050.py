import random
from itertools import accumulate
from collections import Counter

class Question():

    def initialization(self):
        # Generate a random list of numbers within a reasonable range
        self.n = random.randint(2, 7)  # Number of elements: 2 to 10
        self.nums = [random.randint(1, 10) for _ in range(self.n)]  # Numbers: 1 to 20

    def sumOfFlooredPairs(self, nums):
        incs = [0] * (max(nums) + 1)
        counter = Counter(nums)
        for num in counter:
            for j in range(num, len(incs), num):
                incs[j] += counter[num]
        quots = list(accumulate(incs))
        return sum(quots[num] for num in nums) % 1_000_000_007

    def solution(self):
        return self.sumOfFlooredPairs(self.nums)

    def generation(self):
        question = (
            f"Given a list of numbers {self.nums}, calculate the sum of the floor division of all pairs of numbers. "
            f"The floor division of two numbers x and y is defined as the greatest integer less than or equal to x / y. "
            f"Answer the sum modulo 1,000,000,007."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
