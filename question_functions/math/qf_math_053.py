# Q789.py
"""
Question
"How many digits does the decimal equal to $\\frac{54317}{80000}$ have to the right of the decimal point?"
Solution
"We first get the prime factorization of $80000$. \\begin{align*}\n80000 &= 8 \\cdot 10^4 \\\\\n\\qquad &= 2^3 \\cdot 10^4 \\\\\n\\qquad &= 2^3 \\cdot 2^4 \\cdot 5^4 \\\\\n\\qquad &= 2^7 \\cdot 5^4\n\\end{align*}Therefore, we can rewrite $\\frac{54317}{80000}$ as $\\frac{54317}{2^7 \\cdot 5^4}$. If we multiply this fraction by $10^7$, the denominator is eliminated entirely. Note that multiplying by $10^6$ is insufficient, so since $10^7$ is the smallest power of ten we can multiply this fraction by to get an integer, there are $\\boxed{7}$ digits to the right of the decimal point."
"""
from random import *
from fractions import Fraction

# S2.
class Question:
   
    def initialization(self):
        
        base = random()
        decimal_num = len(str(base).split('.')[-1])
        self.answer = randint(1, decimal_num)
        base_ = round(base, self.answer)
        self.coef2 = randint(1, 9) * (10**self.answer)
        self.coef1 = self.coef2 * base_
       
    def solution(self):
        if (self.coef1 / self.coef2) % 1 == 0:
            return 0
        else:
            return len(str(self.coef1 / self.coef2).split('.')[1])

    def generation(self):
        question = "How many digits does the decimal equal to $\\frac{%d}{%d}$ have to the right of the decimal point?" % (self.coef1, self.coef2)
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())