import random

class Question():

    def initialization(self):
        # Randomly generate the target sum (n) within the specified range
        self.target_sum = random.randint(4, 20)  # n must be >= 4 to allow for at least one pair of primes

    def solution(self):
        # Find prime pairs using Sieve of Eratosthenes and logic from the given solution
        n = self.target_sum
        prime = [True] * (n + 1)
        for i in range(2, int(n ** 0.5) + 1):
            if prime[i]:
                for j in range(i * i, n + 1, i):
                    prime[j] = False
        prime[0] = prime[1] = False

        prime_pairs = []
        for i in range(2, n // 2 + 1):
            if prime[i] and prime[n - i]:
                prime_pairs.append([i, n - i])
        return prime_pairs

    def generation(self):
        # Generate the problem statement and calculate the answer
        question = (
            f"Given a target sum {self.target_sum}, find all pairs of prime numbers (p1, p2) such that "
            "p1 + p2 = target_sum and p1 <= p2."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
