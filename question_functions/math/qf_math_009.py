""" 
The two endpoints of a segment are at $(1,4)$ and $(1,10)$. What is the sum of the coordinates of the midpoint of the segment?

The midpoint of the segment is at $\\left(\\frac{1+1}{2},\\frac{4+10}{2}\\right)=(1,7)$, so the sum of the coordinates is $1+7=\\boxed{8}$.
"""
import random
# S3
class Question:
    def initialization(self):
        # 随机生成两个端点的坐标
        self.x1 = random.randint(-10, 10)
        self.y1 = random.randint(-10, 10)
        self.x2 = random.randint(-10, 10)
        self.y2 = random.randint(-10, 10)

    def solution(self):
        # 计算中点的坐标
        xm = (self.x1 + self.x2) / 2
        ym = (self.y1 + self.y2) / 2
        # 计算中点坐标之和
        answer = xm + ym
        if answer % 1 == 0:
            answer = int(answer)
        
        return answer

    def generation(self):
        # 生成问题描述
        question = f"The two endpoints of a segment are at $({self.x1},{self.y1})$ and $({self.x2},{self.y2})$. What is the sum of the coordinates of the midpoint of the segment?"
        # 生成答案
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}

object = Question()
object.initialization()
print(object.generation())
