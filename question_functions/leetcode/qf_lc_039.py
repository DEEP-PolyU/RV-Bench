import random

class Question():
    def initialization(self):
        self.arr = [random.randint(1, 20) for _ in range(random.randint(1, 30))]

    def solution(self):
        n = len(self.arr)
        total_sum = 0

        # Iterate over all possible odd lengths
        for length in range(1, n + 1, 2):
            # Iterate over all possible starting points for the subarray
            for start in range(n - length + 1):
                subarray = self.arr[start:start + length]
                total_sum += sum(subarray)

        return total_sum

    def generation(self):
        question = f"Given an array of positive integers arr = {self.arr}, answer the sum of all possible odd-length subarrays of arr. A subarray is a contiguous subsequence of the array."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
