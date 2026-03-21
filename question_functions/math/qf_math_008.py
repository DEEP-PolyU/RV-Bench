""" 
The vertex of the parabola described by the equation $y=2x^2-4x+4$ is $(m,n)$. What is $m$?

We will complete the square on the given quadratic expression to find the vertex. Factoring 2 from the first two terms, we have \\[y=2(x^2-2x)+4\\]We complete the square inside the parentheses by adding $+1-1$ inside the parentheses to get \\[y = 2(x^2-2x+1-1)+4 =2(x-1)^2+2\\]The graph of an equation of the form $y=a(x-h)^2+k$ is a parabola with vertex at $(h,k)$, so the vertex of our parabola is at $(1,2)$. Thus, $m=\\boxed{1}$.
"""
import random
# S2 
class Question:
    def initialization(self):
        # 随机生成抛物线方程的系数，这里我们使用固定的系数来匹配给定的方程
        while True:
            self.a = random.randint(-10, 10)  # x^2的系数
            self.b = random.randint(-10, 10)  # x的系数
            self.c = random.randint(-10, 10)  # 常数项
            if self.a != 0:
                break

    def solution(self):
        # 计算抛物线的顶点
        m = -self.b / (2 * self.a) 
        n = self.c - (self.b**2 ) / (4 * self.a)  # 顶点的y坐标
        sum = m + n
        return sum

    def generation(self):
        # 生成问题描述
        question = f"The vertex of the parabola described by the equation $y={self.a}x^2+{self.b}x+{self.c}$ is $(m,n)$. What is $m+n$? Only final answer should be rounded to two decimal places but intermediate results should not be rounded."
        # 计算顶点坐标之和
        sum = self.solution()
        return {"Question": question, "Answer": "{:.2f}".format(sum)}

object = Question()
object.initialization()
print(object.generation())
