""" 
Find the smallest number $y$ such that $y^2 = 81$.

There are two numbers whose square is 81; these numbers are 9 and $-9$.  The smallest of these is $\\boxed{-9}$.
"""
# Q450.py
import random

# S3.
class Question:
    def initialization(self):
        self.number = random.randint(1, 20)
        self.target =  self.number ** 2# 接收目标值

    def solution(self):
        # 计算平方根
        positive_root = self.target ** 0.5  # 正平方根
        negative_root = -positive_root  # 负平方根
        return negative_root  # 返回最小的平方根

    def generation(self):
        result = self.solution()
        question = f"Find the smallest number $y$ such that $y^2 = {self.target}$."
        answer = int(result)
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())