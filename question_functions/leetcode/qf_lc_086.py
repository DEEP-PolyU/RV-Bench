import random
import math

class Question():

    def initialization(self):
        # Generate a random array size and values within a smaller range
        self.n = random.randint(3, 4)  # Length of the array
        self.nums = [random.randint(3, 12) for _ in range(self.n)]  # Array elements between 3 and 12

    def check_prime(self, x):
        # Helper function to check if a number is prime
        if x <= 1:
            return False
        for i in range(2, int(math.sqrt(x)) + 1):
            if x % i == 0:
                return False
        return True

    def largest_prime_less_than(self, bound):
        # Find the largest prime less than the given bound
        for num in range(bound - 1, 1, -1):
            if self.check_prime(num):
                return num
        return 0

    def solution(self):
        nums = self.nums[:]
        for i in range(len(nums)):
            # Determine the bound for prime subtraction
            bound = nums[i] if i == 0 else nums[i] - nums[i - 1]
            if bound <= 0:
                return False
            # Find the largest prime less than the bound
            largest_prime = self.largest_prime_less_than(bound)
            nums[i] -= largest_prime
        return True

    def generation(self):
        question = (
            f"Given an array of integers {self.nums}, perform the following operation on each element: "
            f"subtract the largest prime number less than the difference between the current element and the "
            f"previous element (or the element itself if it is the first element). Determine if it is possible "
            f"to make the array strictly increasing after these operations."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}