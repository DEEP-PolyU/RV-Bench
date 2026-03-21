# Q645.py
"""
Question
Find the maximum value of\n\\[f(x) = \\sqrt{8x - x^2} - \\sqrt{14x - x^2 - 48}.\\]
Solution
"We can write\n\\[f(x) = \\sqrt{x(8 - x)} - \\sqrt{(x - 6)(8 - x)}.\\]Thus, $x$ is defined only for $6 \\le x \\le 8.$  Then\n\\begin{align*}\nf(x) &= \\sqrt{8 - x} (\\sqrt{x} - \\sqrt{x - 6}) \\\\\n&= \\sqrt{8 - x} \\cdot \\frac{(\\sqrt{x} - \\sqrt{x - 6})(\\sqrt{x} + \\sqrt{x - 6})}{\\sqrt{x} + \\sqrt{x - 6}} \\\\\n&= \\sqrt{8 - x} \\cdot \\frac{x - (x - 6)}{\\sqrt{x} + \\sqrt{x - 6}} \\\\\n&= \\sqrt{8 - x} \\cdot \\frac{6}{\\sqrt{x} + \\sqrt{x - 6}}.\n\\end{align*}On the interval $6 \\le x \\le 8,$ $\\sqrt{8 - x}$ is decreasing, and $\\sqrt{x} + \\sqrt{x - 6}$ is increasing, which means $\\frac{6}{\\sqrt{x} + \\sqrt{x - 6}}$ is decreasing.  Therefore, the maximum value of $f(x)$ is\n\\[f(6) = \\sqrt{2} \\cdot \\frac{6}{\\sqrt{6}} = \\boxed{2 \\sqrt{3}}.\\]"
"""
from random import *
import math


# S5.
class Question:
   
    def initialization(self):
        self.coef1 = randint(1, 20) # b
        self.coef2 = randint(1, 20)
        self.coef3 = randint(1, 100)

    def solution(self):
        mid = - (self.coef1 / (-2 * self.coef2))
        max = self.coef1 * mid - self.coef2 * mid ** 2 - self.coef3
        max1 = max + 1e-10
        max2 = max - 1e-10
        return "{:.2f}".format(max1) + "; " + "{:.2f}".format(max2)

    def generation(self):
        question = "Find the maximum value of\n\\[f(x) = %dx - %dx^2 - %d \\]. Only final answer should be rounded to two decimal places but intermediate results should not be rounded." % (self.coef1, self.coef2, self.coef3)
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())
