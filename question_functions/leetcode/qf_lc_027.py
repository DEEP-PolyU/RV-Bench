import random
import math
from functools import lru_cache

class Question():

    def initialization(self):

        self.num_colors = random.randint(2, 4)
        self.balls = [random.randint(1, 3) for _ in range(self.num_colors)]

    def solution(self):
        M = len(self.balls)
        N = sum(self.balls)
        F = [math.factorial(n) for n in range(N // 2 + 1)]

        s1 = [0] * M
        s2 = [0] * M

        def find(i):
            if i == M:
                if sum(s1) == sum(s2) and len([n for n in s1 if n]) == len([n for n in s2 if n]):
                    base1 = F[N // 2] // math.prod(F[n] for n in s1)
                    base2 = F[N // 2] // math.prod(F[n] for n in s2)
                    return base1 * base2
                return 0

            s = 0
            for n in range(self.balls[i] + 1):
                s1[i] = n
                s2[i] = self.balls[i] - n
                s += find(i + 1)
            return s

        base = math.factorial(N) // math.prod(math.factorial(n) for n in self.balls)
        probability = find(0) / base
        return round(probability, 4)

    def generation(self):
        question = (f"Given {self.num_colors} colors of balls with counts {self.balls}, what is the probability that two "
                    f"boxes will have the same number of distinct balls when the balls are randomly divided into two "
                    f"equal groups?")
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
