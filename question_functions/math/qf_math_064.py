""" 
The product of all the prime numbers between 1 and 100 is equal to $P$. What is the remainder when $P$ is divided by 16?"

The primes between 1 and 100 are 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, and 97.\n\nWe compute their residues modulo 16: 2, 3, 5, 7, 11, 13, 1, 3, 7, 13, 15, 5, 9, 11, 15, 5, 11, 13, 3, 7, 9, 15, 3, 9, 1.\n\nWe multiply all of these numbers modulo 16, taking advantage of the fact that $3\\cdot 5 \\equiv -1 (\\text{mod }16)$, $7\\cdot9\\equiv -1 (\\text{mod }16)$, $11\\cdot 13\\equiv -1 (\\text{mod }16)$, and $15\\equiv -1(\\text{mod }16)$. We find that our answer is $\\boxed{6}$.","idx":3528}
"""


import random
import math

class Question():

    def initialization(self):

        self.start = random.randint(2, 50)
        self.end = random.randint(self.start + 2, min(self.start + 20, 120))
        self.modulus = random.choice([4, 5, 6, 7, 8, 9, 10, 12, 16])

    def is_prime(self, n):
        if n < 2:
            return False
        for i in range(2, int(math.sqrt(n)) + 1):
            if n % i == 0:
                return False
        return True

    def solution(self):
        find_prime = False
        product = 1
        for num in range(self.start, self.end + 1):
            if self.is_prime(num):
                product *= num
                find_prime = True
        if not find_prime:
            return -1
        return product % self.modulus

    def generation(self):
        question = f"The product of all the prime numbers between {self.start} and {self.end} (inclusive) is equal to $P$. What is the remainder when $P$ is divided by {self.modulus}? If you don't find any prime number, the answer should be -1."
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}


object = Question()
object.initialization()
print(object.generation())
