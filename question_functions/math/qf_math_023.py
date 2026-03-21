"""
Determine the coordinates of the point $P$ on the line $y=-x+6$ such that $P$ is equidistant from the points $A(10,-10)$ and $O(0,0)$ (that is, so that $PA=PO$).  Express your answer as an ordered pair $(a,b)$. 

If $P$ is equidistant from $A$ and $O$, it must lie on the perpendicular bisector of $AO$. Since $A$ has coordinates $(10,-10)$ and $O$ has coordinates $(0,0)$, $AO$ has slope $\\frac{-10-0}{10-0}=-1$.  The perpendicular bisector of $AO$ must have slope $-\\frac{1}{-1}=1$, and must also pass through the midpoint of $AO$, which is $(5,-5)$. Therefore, the perpendicular bisector has equation $y-(-5)=x-5$ or $y=x-10$.\n\n$P$ is the point of intersection of the lines $y=x-10$ and the line $y=-x+6$.  Setting these equations equal and solving for $x$ yields $-x+6=x-10 \\Rightarrow x=8$.  It follows that $y=-8+6=-2$ and $P=(x,y)=\\boxed{(8,-2)}$.
"""

import random
import math
# S2
class Question:
    def initialization(self):
        while True:
            self.ax = random.randint(-10, 10)
            self.ay = random.randint(-10, 10)
            self.m = random.choice([-5, -4, -3, -2, 2, 3, 4, 5, 6])
            self.b = random.randint(1, 10)   
            if self.ax != 0 and self.ay != 0 and (self.ay/self.ax)*self.m!=0:
                break
        
    def solution(self):
        k = -1 / ((self.ay - 0) / (self.ax - 0))
        mid = (self.ax/2, self.ay/2)

        a = (self.b+k*mid[0]-mid[1]) / (k-self.m)
        b = self.m * a + self.b

        a = "{:.2f}".format(a)
        b = "{:.2f}".format(b)
        return f"({a},{b})"

    def generation(self):
        # 生成问题描述
        question = f"Determine the coordinates of the point $P$ on the line $y={self.m}x+{self.b}$ such that $P$ is equidistant from the points $A({self.ax},{self.ay})$ and $O(0, 0)$ (that is, so that $PA=PO$). Express your answer as an ordered pair $(a,b)$. Only final answer should be rounded to two decimal places but intermediate results should not be rounded."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())

