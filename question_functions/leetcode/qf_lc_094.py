import random


class Question():

    def initialization(self):
        # Generate a valid range [low, high] with guaranteed symmetric integers
        symmetric_candidates = [i for i in range(10, 2001) if self.is_symmetric(i)]
        # Ensure the slice does not exceed the list bounds
        max_index = max(len(symmetric_candidates) - 100, 1)
        self.low = random.choice(symmetric_candidates[:max_index])  # Safely choose low
        self.high = random.randint(self.low + 100, min(self.low + 200, 2000))  # Ensure high >= low + 100

    @staticmethod
    def is_symmetric(num):
        s = str(num)
        n = len(s)
        if n % 2 == 1:  # Odd-length numbers can't be symmetric
            return False
        left_sum = sum(int(s[i]) for i in range(n // 2))
        right_sum = sum(int(s[n - i - 1]) for i in range(n // 2))
        return left_sum == right_sum

    def solution(self):
        # Count symmetric integers in the range [low, high]
        count = 0
        for i in range(self.low, self.high + 1):
            if self.is_symmetric(i):
                count += 1
        return count

    def generation(self):
        # Generate the question
        question = (
            f"Given two integers, low = {self.low} and high = {self.high}, "
            "count how many symmetric integers exist in the range [low, high] (inclusive). "
            "An integer is symmetric if it has an even number of digits and the sum of the first half "
            "of the digits equals the sum of the second half."
        )
        # Compute the solution
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
