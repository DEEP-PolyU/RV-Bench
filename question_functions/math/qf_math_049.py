"""
How many integers $m$ are there such that $0<m<100$ and $\\gcd(m,100)$ is a single-digit number?

If $m$ is any integer, then $\\gcd(m,100)$ is one of the positive divisors of $100$: $$1, 2, 4, 5, 10, 20, 25, 50, 100.$$We note that the numbers on this list with more than one digit are all multiples of $10$, with the exception of $25$. Thus, $m$ has a single-digit $\\gcd$ with $100$ if and only if $m$ is not a multiple of either $10$ or $25$. Thus, we just need to count integers $m$ between $0$ and $100$ which are not multiples of $10$ or of $25$.\n\nThere are $99$ integers $m$ such that $0<m<100$. These include nine multiples of $10$ ($10,20,30,\\ldots,80,90$) and two more multiples of $25$ ($25$ and $75$; we don't count $50$ because we already counted it). So, that leaves $99-9-2=\\boxed{88}$ integers whose greatest common divisor with $100$ has a single digit.
"""
import random
import math


class Question:
    def initialization(self):
        # Choose N between 30 and 100 such that N has at least one single-digit divisor greater than 1
        # To ensure this, we'll make N a multiple of a random single-digit number
        single_digit_divisors = [d for d in range(2, 10)]
        self.d = random.choice(single_digit_divisors)
        self.k = random.randint(4, 15)  # Adjust k to keep N within 30 and 100
        self.N = self.d * self.k
        
        # Ensure N is between 30 and 100
        while self.N < 30 or self.N > 100:
            self.k = random.randint(4, 15)
            self.N = self.d * self.k

    def solution(self):
        N = self.N
        m_values = range(1, N)

        # Find all positive divisors of N
        divisors = [i for i in range(1, N + 1) if N % i == 0]

        # Identify single-digit divisors of N greater than 1
        single_digit_divisors = [d for d in divisors if 1 < d < 10]

        # Ensure there is at least one single-digit divisor greater than 1
        if not single_digit_divisors:
            # Reinitialize to ensure N has single-digit divisors greater than 1
            self.initialization()
            self.solution()
            return

        # Count the number of integers m such that gcd(m, N) is a single-digit number
        count = 0
        for m in m_values:
            if math.gcd(m, N) in single_digit_divisors or math.gcd(m, N) == 1:
                count += 1
        # Ensure count is greater than 0
        if count == 0:
            # Reinitialize
            self.initialization()
            self.solution()
            return

        self.answer = count

    def generation(self):
        # Ensure that solution has been computed
        self.solution()
        question = "How many integers $m$ are there such that $0<m<%d$ and $\\gcd(m,%d)$ is a single-digit number?" % (self.N, self.N)
        answer = self.answer
        return {"Question": question, "Answer": str(answer)}

if __name__ == "__main__":
    object = Question()
    object.initialization()
    print(object.generation())
