import random

class Question():
    def initialization(self):
        self.arr = [random.randint(1, 10) for _ in range(random.randint(1, 8))]

    def solution(self):
        MOD = 10**9 + 7
        odd_count = 0
        even_count = 1  # To account for the empty prefix sum (0)
        prefix_sum = 0
        result = 0

        for num in self.arr:
            prefix_sum += num
            if prefix_sum % 2 == 0:
                result += odd_count
                even_count += 1
            else:
                result += even_count
                odd_count += 1

        return result % MOD

    def generation(self):
        question = f"Given an array of integers arr = {self.arr}, answer the number of subarrays with an odd sum. Since the answer can be very large, answer it modulo 10^9 + 7."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
