import random
from math import gcd

class Question():

    def initialization(self):

        self.n = random.randint(2, 5)
        self.a = random.randint(1, 5)
        self.b = random.randint(1, 12)
        self.c = random.randint(1, 13)

    def solution(self):
        def lcm(x, y):
            return x * y // gcd(x, y)

        def total_multiples(number, a, b, c):
            ab = lcm(a, b)
            bc = lcm(b, c)
            ac = lcm(a, c)
            abc = lcm(a, bc)

            return (
                number // a
                + number // b
                + number // c
                - number // ab
                - number // bc
                - number // ac
                + number // abc
            )

        low, high = 1, 2 * 10**9
        while low < high:
            mid = low + (high - low) // 2
            if total_multiples(mid, self.a, self.b, self.c) >= self.n:
                high = mid
            else:
                low = mid + 1
        return low

    def generation(self):
        question = (
            f"An ugly number is a positive integer that is divisible by at least one of "
            f"the numbers {self.a}, {self.b}, or {self.c}. Find the {self.n}-th ugly number."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

if __name__ == "__main__":
    q = Question()
    q.initialization()
    result = q.generation()
    print(result["Question"])
    print(result["Answer"])