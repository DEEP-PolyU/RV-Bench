""" 
Simplify the radical $\\sqrt{2940}$.

We need to find square factors of 2940.  Beginning the search, we can first see it is divisible by 10.  So, $2940=2\\cdot5\\cdot294$.  Looking at 294, we can see it is divisible by 2 and 3.  Taking out these factors, find that $294=2\\cdot3\\cdot49$.  Since $49=7^2$, there is a square factor of 2 and a square factor of 7.  The complete factorization is $2940=2^2\\cdot3\\cdot5\\cdot7^2$.  Therefore, $$\\sqrt{2940}=\\sqrt{2^2\\cdot3\\cdot5\\cdot7^2}=2\\sqrt{3\\cdot5\\cdot7^2}=2\\cdot7\\sqrt{3\\cdot5}=\\boxed{14\\sqrt{15}}$$
"""

import math
import random

class Question():
    def initialization(self):
        self.num = random.randint(10, 100000)
    def solution(self):

        factors = []
        i = 2
        while i * i <= self.num:
            while self.num % i == 0:
                factors.append(i)
                self.num //= i
            i += 1
        if self.num > 1:
            factors.append(self.num)

        square_factor = 1
        remaining_factor = 1
        for factor in factors:
            if factors.count(factor) % 2 == 0:
                square_factor *= factor
            else:
                remaining_factor *= factor

        if remaining_factor == 1:
            return str(int(math.sqrt(square_factor)))
        elif square_factor == 1:
            return "\\sqrt{%d}" % (remaining_factor) # 14\\sqrt{15}
        else:
            return "%d\\sqrt{%d}" % (int(math.sqrt(square_factor)), remaining_factor) # 14\\sqrt{15}

    def generation(self):
        question = "Simplify the radical $\\sqrt{%d}$." % self.num
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())

