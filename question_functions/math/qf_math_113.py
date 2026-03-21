""" 
Given $x = -2$ find the value of $2x^2+3x+4$.

We substitute the value of $x$ into the expression. $$2(-2)^2+3(-2)+4=2(4)-6+4=\\boxed{6}$$
"""
# Q460.py
import random

# S4.
class Question:
    def initialization(self):
        self.x = random.randint(-10, 10)  # 变量 x 的值
        self.a = random.randint(-10, 10)  # 系数 a
        self.b = random.randint(-10, 10)  # 系数 b
        self.c = random.randint(-10, 10)  # 常数 c

    def solution(self):
        # 计算表达式 ax^2 + bx + c
        value = self.a * (self.x ** 2) + self.b * self.x + self.c
        return value

    def generation(self):
        value = self.solution()
        question = f"Given $x = {self.x}$, find the value of ${self.a}x^2 + {self.b}x + {self.c}$."
        answer = f"{value}"
        return {"Question": question, "Answer": answer}

object = Question()
object.initialization()
print(object.generation())