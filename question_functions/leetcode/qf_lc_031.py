import random
import math
import collections


class Question():
    def initialization(self):
        self.nums = [random.randint(1, 5) for _ in range(random.randint(1, 8))]

    def solution(self):
        return sum([math.comb(n, 2) for n in collections.Counter(self.nums).values()])   

    def generation(self):
        question = f"Given an array of integers nums = {self.nums}, answer the number of good pairs. A pair (i, j) is called good if nums[i] == nums[j] and i < j."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
