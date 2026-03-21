import random
from math import perm

class Question():

    def initialization(self):
        # Generate a random integer N within a reasonable range
        self.N = random.randint(1, 1000)  # Range: 1 to 10,00

    def countSpecialNumbers(self, N):
        # Convert N + 1 to a list of digits
        L = list(map(int, str(N + 1)))
        n = len(L)
        # Calculate the number of special integers with fewer digits than n
        res = sum(9 * perm(9, i) for i in range(n - 1))
        s = set()
        # Calculate the number of special integers with exactly n digits
        for i, x in enumerate(L):
            for y in range(i == 0, x):
                if y not in s:
                    res += perm(9 - i, n - i - 1)
            if x in s:
                break
            s.add(x)
        return res

    def solution(self):
        return self.countSpecialNumbers(self.N)

    def generation(self):
        question = (
            f"Given a positive integer {self.N}, count the number of special integers between 1 and {self.N} (inclusive). "
            f"A special integer is a number that has all unique digits."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

