""" 
A parabola $ax^2+bx+c$ contains the points $(-1,0)$, $(0,5)$, and $(5,0)$.  Find the value $100a+10b+c$.

Since the points $(-1,0)$ and $(5,0)$ have the same $y$-value, the axis of symmetry of the parabola must be between these 2 points.  The $x$-value halfway between $-1$ and $5$ is $x=2$.  Therefore the vertex of the parabola is equal to $(2,k)$ for some $k$ and the parabola may also be written as  \\[a(x-2)^2+k.\\] Now we substitute.  The point $(5,0)$ gives  \\[0=a(5-2)^2+k,\\] or  \\[9a+k=0.\\] The point $(0,5)$ gives  \\[5=a(0-2)^2+k\\] or  \\[4a+k=5.\\] Subtracting the second equation from the first gives  \\[(9a+k)-(4a+k)=0-5\\] so $5a=-5$, giving $a=-1$.\n\nSince $a=-1$ and $9a+k=0$ we know that $k=9$ and our parabola is  \\[ax^2+bx+c=-(x-2)^2+9.\\] In order to compute $100a+10b+c$ we can substitute $x=10$ and that gives  \\[100a+10b+c=-(10-2)^2+9=\\boxed{-55}.\\]
"""
import random
from sympy import symbols, Eq, solve, core

class Question:
    def initialization(self):
        self.x1 = random.randint(-5, -1)  
        self.y2 = random.randint(1, 5)
        self.x3 = random.randint(1, 5)  

    def solution(self):
        # 定义符号
        a, b, c = symbols('a b c')
        
        # 建立方程组
        eq1 = Eq(a * self.x1**2 + b * self.x1 + c, 0)  # 点A
        eq2 = Eq(a * 0**2 + b * 0 + c, self.y2)       # 点B
        eq3 = Eq(a * self.x3**2 + b * self.x3 + c, 0)  # 点C

        # 解方程组
        solutions = solve((eq1, eq2, eq3), (a, b, c))
        
        # 获取a, b, c的值
        a_val = solutions[a]
        b_val = solutions[b]
        c_val = solutions[c]

        # 计算100a + 10b + c
        result = 100 * a_val + 10 * b_val + c_val
        if type(result) == core.numbers.Rational:
            answer = "\\frac{%d}{%d}" % (result.p, result.q)
        elif type(result) == core.numbers.Integer:
            answer = int(result)
        return answer

    def generation(self):
        question = f"A parabola $ax^2+bx+c$ contains the points $({self.x1},0)$, $(0,{self.y2})$, and $({self.x3},0)$. Find the value $100a+10b+c$. Express the answer in fraction from or integer."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())