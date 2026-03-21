""" 
How many integers from $-100$ to $100$ are congruent to $3 \\pmod{11}?$

An integer congruent to $3 \\pmod{11}$ can be written as $11n+3$. Therefore, we have the inequality $$-100 \\le 11n+3 \\le 100$$We solve for the inequality by subtracting each term by $3$ and then dividing by $11$ to get  $$-103 \\le 11n \\le 97 \\rightarrow -\\frac{103}{11} \\le n \\le \\frac{97}{11}$$The smallest integer greater than $-\\frac{103}{11}$ is $-9$ and the largest integer less than $\\frac{97}{11}$ is $8$. There are $\\boxed{18 \\text{ integers}}$ from $-9$ to $8$.
"""



# S4
import math
import random
class Question():
    def initialization(self):
        # Randomly generate the modulus and remainder
        self.modulus = random.randint(2, 20)  # Random modulus between 2 and 20
        self.remainder = random.randint(0, self.modulus - 1)  # Random remainder in [0, modulus-1]

    def count_congruent_numbers(self, start, end, remainder, modulus):
        # Find the smallest number >= start that is congruent to remainder modulo modulus
        if start % modulus > remainder:
            first = start + (modulus - start % modulus + remainder)
        else:
            first = start + (remainder - start % modulus)

        # If start itself satisfies the congruence
        if start % modulus == remainder:
            first = start

        # Check if the first number is within the range
        if first > end:
            return 0

        # Count numbers with step size equal to modulus
        count = (end - first) // modulus + 1
        return count
    def solution(self):

        # Problem-specific range
        start = -100
        end = 100

        # Calculate the result
        result = self.count_congruent_numbers(start, end, self.remainder, self.modulus)
        return result

    def generation(self):
        question = "How many integers from $-100$ to $100$ are congruent to $%d \\pmod{%d}?$" % (self.remainder, self.modulus)
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())