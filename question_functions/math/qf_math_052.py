""" 
Let $n$ be the smallest positive integer such that $mn$ is a perfect $k$th power of an integer for some $k \\ge 2$, where $m=2^{1980} \\cdot 3^{384} \\cdot 5^{1694} \\cdot 7^{343}$. What is $n+k$?

Note $1980 = 2^2 3^2 5^1 11^1$, $384=2^7 3^1$, $1694 = 2^1 7^1 11^2$, and $343=7^3$. Their GCD is $1$, so the integer $m$ is not a perfect power (i.e., we can't take $n=1$). We need $n=2^a3^b5^c7^d$ (any other prime factors of $n$ would be superfluous) such that $(1980+a,384+b,1694+c,343+d)$ has GCD greater than $1$ (i.e., we must use $n$ to \"modify\" the exponents of the primes in the prime factorization to get an integer $mn$ which actually is a perfect power).\n\nFirst we search for a prime which divides at least three of the exponents $1980$, $384$, $1694$, and $343$, which would mean we only have to modify one of them (hence have $n$ be a prime power). This, however, is only true of the prime $2$, and the exponent not divisible by $2$ is $343$, which is the exponent of 7 in $m$. Therefore, to modify only one of the exponents, we would need $(a,b,c,d)=(0,0,0,1)$, giving $n=7$. But there is one number less than $7$ which has more than one prime divisor, and that is $6$. Furthermore, $7 \\mid 1694, 343$, and $1980 \\equiv 384 \\equiv -1 \\mod{7}$, so if we set $a=b=1$ and $c=d=0$, we find that $(1980+a,384+b,1694+c,343+d)$ has $7$ as a divisor.\n\nThis gives $n=6$, which is therefore the smallest value such that $mn$ is a perfect power. In this case, $mn$ is a perfect $7$th power, so $k=7$. Thus $n+k=6+7=\\boxed{13}$.
"""
import random
import math
from math import gcd
from itertools import product

class Question():
    def initialization(self):
        # Choose small primes to keep numbers manageable
        self.primes = [2, 3, 5, 7]

        # Randomly select exponents between 1 and 5 for each prime
        exponents = {}
        for p in self.primes:
            exponents[p] = random.randint(1, 20)

        # Ensure that the GCD of the exponents is 1 so that m is not already a perfect power
        exponents_list = list(exponents.values())
        gcd_exponents = math.gcd(*exponents_list)
        while gcd_exponents != 1:
            # Reassign exponents until GCD is 1
            for p in exponents:
                exponents[p] = random.randint(1, 5)
            exponents_list = list(exponents.values())
            gcd_exponents = math.gcd(*exponents_list)

        self.exponents = exponents
        # Store m as a dictionary of prime powers
        self.m = exponents.copy()

    def solution(self):
        # m_exponents = self.exponents.copy()
        # max_exponent = max(m_exponents.values())

        # # Try possible k values from the maximum exponent down to 2
        # for k in range(max_exponent, 1, -1):
        #     n_exponents = {}
        #     # For each prime, calculate the additional exponent needed
        #     for p in self.primes:
        #         e_p = m_exponents[p]
        #         n_p = (-e_p) % k  # n_p is the smallest non-negative integer such that e_p + n_p ≡ 0 mod k
        #         n_exponents[p] = n_p
        #     # Verify that adjusted exponents are all non-negative
        #     if all(n_p >= 0 for n_p in n_exponents.values()):
        #         # Check if adjusted exponents are divisible by k
        #         if all((m_exponents[p] + n_exponents[p]) % k == 0 for p in self.primes):
        #             # Compute n as the product of p^{n_p}
        #             n = 1
        #             for p in self.primes:
        #                 n *= p ** n_exponents[p]
        #             # Store the found values
        #             self.n = n
        #             self.k = k
        #             self.answer = self.n + self.k
        #             return  # Exit after finding the minimal n and maximal k
        # # If no valid k is found (which is unlikely), reinitialize
        # self.initialization()
        # self.solution()

        a,b,c,d = self.exponents[2], self.exponents[3], self.exponents[5], self.exponents[7]
        min_value = float('inf')
        best_combination = None
        for m, n, j, k in product(range(50), repeat=4): 
            new_a = a + m
            new_b = b + n
            new_c = c + j
            new_d = d + k

            if self.gcd_multiple([new_a, new_b, new_c, new_d]) >= 2:
                current_value = 2**m * 3**n * 5**j * 7**k
                if current_value < min_value:
                    min_value = current_value
                    best_combination = (new_a, new_b, new_c, new_d, m, n, j, k)
        if best_combination:
            new_a, new_b, new_c, new_d, m, n, j, k = best_combination
            n = 2**m * 3**n * 5**j * 7**k
            k = self.gcd_multiple([new_a, new_b, new_c, new_d])
            self.answer = n+k
        else:
            raise "need check"

    def gcd_multiple(self, numbers):
        result = numbers[0]
        for num in numbers[1:]:
            result = gcd(result, num)
        return result

    def generation(self):
        self.solution()
        m_terms = [f"{p}^{{{e}}}" for p, e in self.m.items()]
        m_str = " \\cdot ".join(m_terms)
        question = "Let $n$ be the smallest positive integer such that $mn$ is a perfect $k$th power of an integer for some $k \\ge 2$, where $m=%s$. What is $n+k$?" % m_str
        answer = self.answer
        return {"Question": question, "Answer": f"{answer}"}

object = Question()
object.initialization()
print(object.generation())
