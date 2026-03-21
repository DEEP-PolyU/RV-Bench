"""
What is the sum of $101_2$ and $1011_2$? Express your answer in base 2.

The rules of addition work in base 2 as well as base 10.  Carry any sum greater than 1 to the next place value: \\[\n\\begin{array}{r@{}r@{}r@{}r@{}r}\n& \\text{\\scriptsize{1}\\hspace{0.3mm}} & \\text{\\scriptsize{1}\\hspace{0.3mm}} & \\text{\\scriptsize{1}\\hspace{0.3mm}} & \\phantom{1} \\\\\n& 1 & 0 & 1 & 1 \\\\\n+ & & 1 & 0 & 1 \\\\ \\hline\n1 & 0 & 0 & 0 & 0\n\\end{array}\n\\] The sum is $\\boxed{10000_2}$.
"""

from random import *

class Question:
    def initialization(self):
        self.a = bin(randint(0, 100))[2:]
        self.b = bin(randint(0, 100))[2:]

    def solution(self):
        num1 = int(self.a, 2)
        num2 = int(self.b, 2)
        num = num1 + num2

        return bin(num)[2:]

    def generation(self):
        question = f"What is the sum of ${self.a}_2$ and ${self.b}_2$? Express your answer in base 2."
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}

object = Question()
object.initialization()
print(object.generation())