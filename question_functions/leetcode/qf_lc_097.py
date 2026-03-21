import random

class Question():

    def initialization(self):
        # Randomize variables within reasonable ranges to ensure solvability
        self.n = random.randint(10, 50)  # Upper limit for range [1, n]
        self.m = random.randint(2, min(10, self.n // 2))  # Divisor within a feasible range

    def solution(self):
        # Calculate the difference between divisible and non-divisible sums
        total_sum = (1 + self.n) * self.n // 2  # Sum of all integers from 1 to n
        divisible_sum = (1 + self.n // self.m) * (self.n // self.m) * self.m // 2  # Sum of multiples of m
        non_divisible_sum = total_sum - divisible_sum
        return non_divisible_sum - divisible_sum

    def generation(self):

        question = (
            f"Given a range of integers from 1 to {self.n}, calculate the difference between "
            f"the sum of numbers not divisible by {self.m} and the sum of numbers divisible by {self.m}."
        )

        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}