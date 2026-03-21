import random

class Question():

    def initialization(self):
        # Randomly generate the upper limit for the range
        self.n = random.randint(7, 15)  # Choose a reasonable upper limit to keep calculations manageable

    def solution(self):
        # Calculate the sum of all numbers divisible by 3, 5, or 7
        result = [num for num in range(1, self.n + 1) if num % 3 == 0 or num % 5 == 0 or num % 7 == 0]
        return sum(result)

    def generation(self):
        # Generate the problem statement
        question = (
            f"Given a positive integer n = {self.n}, calculate the sum of all integers between 1 and n (inclusive) "
            f"that are divisible by 3, 5, or 7."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
