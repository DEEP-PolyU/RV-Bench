"""
Find the greatest common divisor of $3339$, $2961$, and $1491$.

We can perform the Euclidean Algorithm two times.\n\nFirst, we use it for $3339$ and $2961$. \\begin{align*}\n\\text{gcd}\\,(3339,2961) &=\\text{gcd}\\,(3339-2961,2961)\\\\\n&=\\text{gcd}\\,(378,2961)\\\\\n&=\\text{gcd}\\,(378,2961-378 \\cdot 7)\\\\\n&=\\text{gcd}\\,(378,315)\\\\\n&=\\text{gcd}\\,(378-315,315)\\\\\n&=\\text{gcd}\\,(63,315)\\\\\n\\end{align*}Since $63$ is a divisor of $315$, the greatest common divisor of $3339$ and $2961$ is $63$.\n\nNext, we can find the greatest common divisor of $63$ and $1491$, also using the Euclidean Algorithm. \\begin{align*}\n\\text{gcd}\\,(63,1491) &=\\text{gcd}\\,(63,1491-63 \\cdot 23)\\\\\n&=\\text{gcd}\\,(63,42)\\\\\n\\end{align*}Since $63=3 \\cdot 21$ and $42=2 \\cdot 21$, the greatest common divisor is $\\boxed{21}$.
"""

# Q468.py
import math
from functools import reduce
import random

# S6.
class Question:
    def initialization(self):
        self.a = random.randint(1000, 10000)
        self.b = random.randint(1000, 10000)
        self.c = random.randint(1000, 10000)
        self.numbers = [self.a, self.b, self.c] 

    def solution(self):
        return reduce(math.gcd, self.numbers)

    def generation(self):
        reduce = self.solution()
        question = f"Find the greatest common divisor of ${self.a}$, ${self.b}$, and ${self.c}$."
        answer = f"{reduce}"
        return {"Question": question, "Answer": answer}


object = Question()
object.initialization()
print(object.generation())