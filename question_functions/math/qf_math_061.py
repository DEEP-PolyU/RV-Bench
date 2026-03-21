"""
Find the number of positive divisors of 9!.

The prime factorization of 9! is\n\\[2^7 \\cdot 3^4 \\cdot 5 \\cdot 7,\\]so from the formula for the number of factors of a number, the number of factors of 9! is $(7+1)(4+1)(1+1)(1+1) = \\boxed{160}.$
"""

import random
from collections import Counter
import math

class Question:
    def initialization(self):
        self.a = random.randint(2, 30)

    def prime_factors(self, n):
        factors = Counter()
        while n % 2 == 0:
            factors[2] += 1
            n //= 2
        for i in range(3, int(math.sqrt(n)) + 1, 2):
            while n % i == 0:
                factors[i] += 1
                n //= i
        if n > 2:
            factors[n] += 1
        return factors

    def factorial_prime_factors(self, n):
        total_factors = Counter()
        for i in range(2, n + 1):
            total_factors += self.prime_factors(i)
        return total_factors

    def solution(self):
        factors = self.factorial_prime_factors(self.a)
        num_divisors = 1
        for exponent in factors.values():
            num_divisors *= (exponent + 1)
        return num_divisors

    def generation(self):
        question = f"Find the number of positive divisors of {self.a}!."
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}

object = Question()
object.initialization()
print(object.generation())