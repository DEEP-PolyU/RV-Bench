"""
Express $0.\\overline{54}$ as a fraction in lowest terms.

Let $x=0.\\overline{54}$. Then $100x=54.\\overline{54}$, and $100x-x=54.\\overline{54}-54 \\implies 99x = 54$. Therefore, $0.\\overline{54}=\\frac{54}{99}$. This simplifies to $\\boxed{\\frac{6}{11}}$, when both the numerator and the denominator are divided by $9$.
"""

# S3
from math import gcd
import random
class Question():
    def initialization(self):
        self.n = random.randint(1, 99)
        self.original_problem = "Express $0.\\overline{54}$ as a fraction in lowest terms."

    def solution(self):
        # Parse the repeating part
        repeating_part = str(self.n)
        n = len(repeating_part)  # Length of the repeating part

        # Let x = 0.repeating_part
        # Multiply by 10^n to shift the repeating part:
        # e.g., 100x = 54.5454... and x = 0.5454...
        numerator = int(repeating_part)  # Treat the repeating digits as an integer
        denominator = 10 ** n - 1  # e.g., for "54", 99 (10^2 - 1)

        # Simplify the fraction
        common_divisor = gcd(numerator, denominator)
        numerator //= common_divisor
        denominator //= common_divisor
        answer = ""
        answer += "\\frac{%d}{%d}" % (numerator, denominator)
        if denominator == 1:
            answer += "; " + str(numerator)

        return answer

    def generation(self):
        question = "Express $0.\\overline{%d}$ as a fraction in lowest terms." % self.n
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}


object = Question()
object.initialization()
print(object.generation())