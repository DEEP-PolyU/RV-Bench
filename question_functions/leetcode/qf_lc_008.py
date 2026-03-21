import random

class Question:

    def initialization(self):
        # Randomly generate the value of n within reasonable constraints
        self.n = random.randint(0, 20)  # n can range from 0 to 20

    def solution(self):
        if self.n < 3:
            return 0 if self.n == 0 else 1

        a, b, c = 0, 1, 1

        for i in range(2, self.n):
            a, b, c = b, c, a + b + c

        return c

    def generation(self):
        question = f"The Tribonacci sequence T(n) is defined as follows: T(0) = 0, T(1) = 1, T(2) = 1, and T(n) = T(n-1) + T(n-2) + T(n-3) for n >= 3. What is the value of T({self.n})?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
