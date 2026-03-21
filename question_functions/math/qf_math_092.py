
""" 
Divide the reciprocal of $\\frac{5}{6}$ by the reciprocal of the reciprocal of $\\frac{5}{6}$.

The reciprocal of $\\frac{5}{6}$ is $\\frac{6}{5}$.  The reciprocal of the reciprocal  of $\\frac{5}{6}$ must then be the reciprocal of $\\frac{6}{5}$, which is $\\frac{5}{6}$.  Thus, the reciprocal of $\\frac{5}{6}$ divided by the reciprocal of the reciprocal of $\\frac{5}{6}$ is $\\frac{6}{5}\\div\\frac{5}{6}=\\frac{6}{5}\\cdot\\frac{6}{5}=\\boxed{\\frac{36}{25}}$.
"""

# Q436.py
# 导入 Fraction 类用于处理分数
from fractions import Fraction
import random

# S4.
class Question:
    def initialization(self):
        self.a = random.randint(1, 10)
        self.b = random.randint(1, 10)
        self.fraction = Fraction(self.a, self.b)

    def solution(self):
        # 计算倒数
        reciprocal = 1 / self.fraction
        # 计算倒数的倒数
        reciprocal_of_reciprocal = 1 / reciprocal
        # 计算最终结果
        result = reciprocal / reciprocal_of_reciprocal
        if result.denominator == 1:
            return "%d" % result.numerator
        else:
            return "\\frac{%d}{%d}" % (result.numerator, result.denominator)

    def generation(self):
        result = self.solution()
        question = (
            f"Divide the reciprocal of $\\frac{{{self.fraction.numerator}}}{{{self.fraction.denominator}}}$ "
            f"by the reciprocal of the reciprocal of $\\frac{{{self.fraction.numerator}}}{{{self.fraction.denominator}}}$."
        )
        
        return {"Question": question, "Answer": result}

object = Question()
object.initialization()
print(object.generation())