""" 
How many of the first one hundred positive integers are divisible by $3, 4,$ and $5?$

We could do this by the divisibility rules, but that would be quite tedious. It's easier to note that a number divisible by $3, 4,$ and $5$ must be divisible by their product, $3 \\times 4 \\times 5 = 60$. This is because a number which is divisible by several integers must be divisible by their least common multiple -- however, since $3, 4,$ and $5$ are relatively prime, the least common multiple is just the product of all three. Clearly, there is only one number between $1$ and $100$ divisible by $60;$ that is, $60$ itself. Thus there is only $\\boxed{1}$ such number.
"""
import random
import math

class Question():
    def initialization(self):
        self.a, self.b, self.c = random.sample(range(1, 10), 3)
        self.d = random.randint(500, 5000)
    def solution(self):
        def lcm(a, b):
            return abs(a * b) // math.gcd(a, b)

        lcm_a_b_c = lcm(lcm(self.a, self.b), self.c)
        return self.d // lcm_a_b_c


    def generation(self):
        question = f"How many of the first {self.d} positive integers are divisible by {self.a}, {self.b} and {self.c}?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())