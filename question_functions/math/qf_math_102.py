""" 
Find the smallest positive value of $x$ such that\n\\[\\tan 20^\\circ + 2 \\tan 50^\\circ = \\tan x^\\circ.\\]

We can start by looking at the expression $\\tan 20^\\circ + \\tan 50^\\circ.$  This shows up when applying the tangent addition formula to $20^\\circ$ and $50^\\circ$:\n\\[\\tan 70^\\circ = \\tan (20^\\circ + 50^\\circ) = \\frac{\\tan 20^\\circ + \\tan 50^\\circ}{1 - \\tan 20^\\circ \\tan 50^\\circ},\\]so\n\\begin{align*}\n\\tan 20^\\circ + \\tan 50^\\circ &= \\tan 70^\\circ (1 - \\tan 20^\\circ \\tan 50^\\circ) \\\\\n&= \\tan 70^\\circ - \\tan 20^\\circ \\tan 50^\\circ \\tan 70^\\circ.\n\\end{align*}Since $20^\\circ + 70^\\circ = 90^\\circ,$ $\\tan 20^\\circ \\tan 70^\\circ = 1,$ so\n\\[\\tan 20^\\circ + \\tan 50^\\circ = \\tan 70^\\circ - \\tan 50^\\circ.\\]Therefore, $\\tan 20^\\circ + 2 \\tan 50^\\circ = \\tan 70^\\circ,$ so $x = \\boxed{70}.$
"""
import math
import random
from sympy import symbols, Eq, solve, tan
# S3
class Question:
    def initialization(self):
        # 随机生成两个角度，确保它们在0到90度之间
        self.angle1 = random.choice([10,20,30,40,50,60,70,80,90])
        self.angle2 = random.choice([10,20,30,40,50,60,70,80,90])

    def solution(self):
        # 定义符号
        x = symbols('x')
        
        # 计算方程的左边
        left_side = tan(math.radians(self.angle1)) + 2 * tan(math.radians(self.angle2))
        
        # 解方程 tan(x) = left_side
        # 由于我们要找最小的正解，我们使用周期性和对称性的性质
        # tan函数的周期为180度，因此我们可以从0到180度之间寻找解
        solutions = solve(Eq(tan(x), left_side), x)
        # 将解从弧度转换为度
        solutions_degrees = [math.degrees(sol) for sol in solutions if math.degrees(sol) > 0 and math.degrees(sol) < 180]
        # 找到最小的正解
        if solutions_degrees:
            smallest_positive_x = min(solutions_degrees)
        else:
            smallest_positive_x = None  # 如果没有解，则返回None
        
        return "{:.2f}".format(smallest_positive_x)

    def generation(self):
        question = f"Find the smallest positive value of $x$ such that\n\\[\\tan {self.angle1}^\\circ + 2 \\tan {self.angle2}^\\circ = \\tan x^\\circ.\\] Only final answer should be rounded to two decimal places but intermediate results should not be rounded."
        smallest_x = self.solution()
        if smallest_x is not None:
            answer = f"{smallest_x}"
        else:
            answer = "There is no positive solution for x."
        return {"Question": question, "Answer": answer}


object = Question()
object.initialization()
print(object.generation())