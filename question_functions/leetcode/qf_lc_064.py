import random

class Question():

    def initialization(self):
        # Generate random values for k and n within a reasonable range
        self.k = random.randint(2, 7)  # Base k: 2 to 9
        self.n = random.randint(1, 5)  # Number of k-mirror numbers: 1 to 5

    def kMirror(self, k, n):
        def fn(x):
            """Return next k-symmetric number."""
            n = len(x) // 2
            for i in range(n, len(x)):
                if int(x[i]) + 1 < k:
                    x[i] = x[~i] = str(int(x[i]) + 1)
                    for ii in range(n, i):
                        x[ii] = x[~ii] = '0'
                    return x
            return ["1"] + ["0"] * (len(x) - 1) + ["1"]

        x = ["0"]
        ans = 0
        for _ in range(n):
            while True:
                x = fn(x)
                val = int("".join(x), k)
                if str(val)[::-1] == str(val):
                    break
            ans += val
        return ans

    def solution(self):
        return self.kMirror(self.k, self.n)

    def generation(self):
        question = (
            f"Find the sum of the smallest {self.n} numbers that are palindromic in both base 10 and base {self.k}. "
            f"A number is palindromic if it reads the same forwards and backwards."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
